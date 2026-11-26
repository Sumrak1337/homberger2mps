import pyomo.environ as pyo

import numpy as np
from src.datamanager import DataManager

class HombergerModel(pyo.ConcreteModel):  # pylint: disable=too-many-ancestors
    def __init__(self, data: DataManager):
        super().__init__()
        self.data = data

    def build(self):
        self._add_sets()
        self._add_parameters()
        self._add_variables()
        self._add_constraints()
        self._add_objective()

    def _add_sets(self) -> None:
        self.K = pyo.Set(initialize=range(self.data.parameters["scalars"].to_dict()["number"][0]))
        self.N = pyo.Set(initialize=self.data.sets["N"])
        self.C = pyo.Set(initialize=self.data.sets["C"])

    def _add_parameters(self) -> None:
        self.capacity = pyo.Param(initialize=self.data.parameters["scalars"].to_dict()["capacity"][0])
        self.demand = pyo.Param(self.N, initialize=self.data.parameters["demand"].set_index("node").value.to_dict())
        self.service_time = pyo.Param(self.N, initialize=self.data.parameters["service_time"].set_index("node").value.to_dict())
        self.bigM = 1e6
        self.ready_time = pyo.Param(self.N, initialize=self.data.parameters["ready_time"].set_index("node").value.to_dict())
        self.due_date = pyo.Param(self.N, initialize=self.data.parameters["due_date"].set_index("node").value.to_dict())

        coords = self.data.sets["coordinates"][['x', 'y']].to_numpy()
        nodes = self.data.sets["coordinates"]['node'].to_numpy()

        diff = coords[:, np.newaxis, :] - coords[np.newaxis, :, :]
        dist_matrix = np.sqrt((diff ** 2).sum(axis=2))

        # TODO: wrong
        self.distance = pyo.Param(self.N, self.N, initialize={node1: {node2: float(dist_matrix[i, j]) for j, node2 in enumerate(range(len(nodes)))} for i, node1 in enumerate(range(len(nodes)))})
        exit()

    def _add_variables(self) -> None:
        self.x = pyo.Var(self.N, self.N, self.K, within=pyo.Binary)
        self.omega = pyo.Var(self.N, self.K)

    def _add_constraints(self) -> None:
        @self.Constraint(self.C)
        def customer_visit(model, i):
            return sum(model.x[i, j, k] for k in model.K for j in model.N) == 1

        @self.Constraint(self.K)
        def vehicle_capacity(model, k):
            return sum(model.demand[i] * sum(model.x[i, j, k] for j in model.N) for i in model.C) <= model.capacity

        @self.Constraint(self.K)
        def start_constraint(model, k):
            return sum(model.x["depot", j, k] for j in model.N) == 1

        @self.Constraint(self.C, self.K)
        def middle_constraint(model, h, k):
            return sum(model.x[i, h, k] for i in model.N) - sum(model.x[h, j, k] for j in model.N) == 0

        @self.Constraint(self.K)
        def end_constraint(model, k):
            return sum(model.x[i, "depot", k] for i in model.N) == 1

        @self.Constraint(self.N, self.N, self.K)
        def time_windows_constraint(model, i, j, k):
            return model.omega[i, k] + model.service_time[i] + model.distance[i, j] - model.bigM * (1 - model.x[i, j, k]) <= model.omega[j, k]

        @self.Constraint(self.N, self.K)
        def time_windows_bound(model, i, k):
            return model.ready_time[i], model.omega[i, k], model.due_date[i]


    def _add_objective(self):
        self.obj = pyo.Objective(expr=1000 * sum(self.x["depot", j, k] for j in self.C for k in self.K), sense=pyo.minimize)

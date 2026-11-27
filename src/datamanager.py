from typing import Any, Dict

import pandas as pd


class DataManager:
    def __init__(self, json_data: Dict[str, Any]):
        self.data = json_data
        self.parameters: Dict[str, pd.DataFrame] = {}
        self.sets: Dict[str, pd.DataFrame] = {}

        self._preprocessing()

    def _preprocessing(self) -> None:
        customers = pd.DataFrame(self.data["customers"])

        self.sets["coordinates"] = customers[["node", "x", "y"]]
        self.sets["N"] = customers["node"]
        self.sets["C"] = customers["node"][customers["node"] != "depot"]

        self.parameters["demand"] = customers[["node", "demand"]].rename(
            columns={"demand": "value"}
        )
        self.parameters["ready_time"] = customers[
            ["node", "ready_time"]
        ].rename(columns={"ready_time": "value"})
        self.parameters["due_date"] = customers[["node", "due_date"]].rename(
            columns={"due_date": "value"}
        )
        self.parameters["service_time"] = customers[
            ["node", "service_time"]
        ].rename(columns={"service_time": "value"})
        self.parameters["scalars"] = pd.DataFrame(
            {
                "number": [self.data["number"]],
                "capacity": [self.data["capacity"]],
            }
        )

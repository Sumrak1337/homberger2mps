import json
from pathlib import Path
from typing import Any, Dict

from src.constants import INPUT_PATH, OUTPUT_PATH


def txt2json(file: str) -> Dict[str, Any]:
    lines = Path(INPUT_PATH, file).read_text(encoding="utf-8").splitlines()

    name = lines[0]
    number, capacity = map(int, lines[4].split())
    d = {"name": name, "number": number, "capacity": capacity, "customers": []}
    for line in lines[9:]:
        node, x, y, demand, ready_time, due_date, service_time = map(
            int, line.split()
        )
        if node == 0:
            node = "depot"

        d["customers"].append(
            {
                "node": str(node),
                "x": x,
                "y": y,
                "demand": demand,
                "ready_time": ready_time,
                "due_date": due_date,
                "service_time": service_time,
            }
        )

    with open(OUTPUT_PATH + f"{name}.json", "w", encoding="utf-8") as output:
        json.dump(d, output, indent=4)

    return d

import os
import time

from tqdm import tqdm

from src.constants import INPUT_PATH
from src.datamanager import DataManager
from src.model.model import HombergerModel
from src.utils import txt2json

if __name__ == "__main__":
    t = time.time()
    for file in tqdm(os.listdir(INPUT_PATH)):
        try:
            json_data = txt2json(file=file)

            data = DataManager(json_data=json_data)
            model = HombergerModel(data=data)
            model.build()

            # to mps
            model.write(
                filename=f"results/{file.split('.')[0]}.mps",
                io_options={"symbolic_solver_labels": True},
            )
        except Exception:
            print(f"file {file} doesn't create")
            continue

    print(f"Total time: {time.time() - t:.3f} sec")

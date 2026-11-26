import os

import time
from src.constants import INPUT_PATH
from src.datamanager import DataManager
from src.model.model import HombergerModel
from src.utils import txt2json


if __name__ == '__main__':
    t = time.time()
    for file in os.listdir(INPUT_PATH):
        # try:
        file = "C1_2_1.TXT"
        json_data = txt2json(file=file)

        data = DataManager(json_data=json_data)
        model = HombergerModel(data=data)
        model.build()

        # to mps
        model.write(filename=f"results/{file.split('.')[0]}.mps", io_options={"symbolic_solver_labels": True})
        # except Exception:
        #     print(f"file {file} doesn't created")
        #     continue
        # break

    print(f"Total time: {time.time() - t:.3f} sec")

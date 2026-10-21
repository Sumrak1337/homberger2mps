import os

from src.constants import INPUT_PATH
from src.datamanager import DataManager
from src.utils import txt2json


if __name__ == '__main__':
    for file in os.listdir(INPUT_PATH):
        json_data = txt2json(file=file)

        data = DataManager(json_data=json_data)
        break

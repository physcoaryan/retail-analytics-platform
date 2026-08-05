import os
import pandas as pd


class DataLoader:

    def __init__(self, data_path):
        self.data_path = data_path

    def load_all_datasets(self):

        datasets = {}

        csv_files = [
            file for file in os.listdir(self.data_path)
            if file.endswith(".csv")
        ]

        for file in csv_files:
            path = os.path.join(self.data_path, file)
            datasets[file] = pd.read_csv(path)

        return datasets
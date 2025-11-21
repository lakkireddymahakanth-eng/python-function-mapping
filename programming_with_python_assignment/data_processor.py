import numpy as np
import pandas as pd
from database import DatabaseHandler
from exceptions import FunctionMappingError

class DataProcessor:
    def __init__(self, train_df: pd.DataFrame, ideal_df: pd.DataFrame):
        self.train_df = train_df
        self.ideal_df = ideal_df
        self.selected = {}
        self.db = DatabaseHandler()

    def _deviation(self, a: np.ndarray, b: np.ndarray) -> float:
        return np.sum((a - b) ** 2)

    def select_best_ideal_functions(self):
        train_cols = ['y1', 'y2', 'y3', 'y4']
        ideal_cols = [f'y{i}' for i in range(1, 51)]

        for t_col in train_cols:
            best_dev = float('inf')
            best_ideal = None
            train_vals = self.train_df[t_col].values

            for i_col in ideal_cols:
                if i_col not in self.ideal_df.columns:
                    continue
                ideal_vals = self.ideal_df[i_col].values
                dev = self._deviation(train_vals, ideal_vals)
                if dev < best_dev:
                    best_dev = dev
                    best_ideal = i_col

            self.selected[t_col] = (best_ideal, best_dev)
            print(f"Selected {best_ideal} for {t_col} (dev={best_dev:.2f})")

        return self.selected

    def map_test_point(self, x: float, y: float):
        factor = np.sqrt(2)
        for train_y, (ideal_y, train_dev) in self.selected.items():
            ideal_row = self.ideal_df[self.ideal_df['x'] == x]
            if ideal_row.empty:
                continue
            ideal_val = ideal_row[ideal_y].iloc[0]
            delta = abs(y - ideal_val)
            if delta <= factor * np.sqrt(train_dev):
                result = {
                    'x': x,
                    'y': y,
                    'delta_y': delta,
                    'ideal_function_no': ideal_y
                }
                self.db.insert_test_result(result)
                return result
        raise FunctionMappingError(f"No match for ({x}, {y})")
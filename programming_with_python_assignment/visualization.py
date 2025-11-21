from bokeh.plotting import figure, output_file, show
from bokeh.layouts import column
import pandas as pd

class Visualizer:
    def __init__(self, train_df, ideal_df, test_df):
        self.train_df = train_df
        self.ideal_df = ideal_df
        self.test_df = test_df

    def _plot_pair(self, train_y, ideal_y):
        p = figure(title=f"{train_y} vs {ideal_y}", x_axis_label='x', y_axis_label='y')
        x = self.train_df['x']
        p.circle(x, self.train_df[train_y], legend_label=train_y, color='blue', size=6)
        p.line(x, self.ideal_df[ideal_y], legend_label=ideal_y, color='red', line_width=2)

        matched = self.test_df[self.test_df['ideal_function_no'] == ideal_y]
        if not matched.empty:
            p.circle(matched['x'], matched['y'], color='green', size=8, legend_label='Test Points')
        return p

    def generate(self, selected):
        output_file("function_mapping.html")
        plots = [self._plot_pair(ty, iy) for ty, (iy, _) in selected.items()]
        show(column(*plots))
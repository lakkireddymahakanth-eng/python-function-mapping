import pandas as pd
from data_processor import DataProcessor
from visualization import Visualizer
from database import DatabaseHandler
from exceptions import DataFormatError

def load_csv(path: str, required: list) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise DataFormatError(f"{path} missing columns: {missing}")
    return df

def main():
    # Load data
    train = load_csv('train.csv', ['x', 'y1', 'y2', 'y3', 'y4'])
    ideal = load_csv('ideal.csv', ['x'] + [f'y{i}' for i in range(1, 51)])
    test = load_csv('test.csv', ['x', 'y'])

    # Save to DB
    db = DatabaseHandler()
    db.insert_train_data(train)
    db.insert_ideal_data(ideal)

    # Process
    proc = DataProcessor(train, ideal)
    selected = proc.select_best_ideal_functions()

    # Map test points
    results = []
    for _, row in test.iterrows():
        try:
            res = proc.map_test_point(row['x'], row['y'])
            results.append(res)
        except Exception as e:
            print(e)

    test_df = pd.DataFrame(results)

    # Visualize
    viz = Visualizer(train, ideal, test_df)
    viz.generate(selected)

    print("\nDone! Open 'function_mapping.html'")
    print("Database saved as 'ideal_functions.db'")

if __name__ == "__main__":
    main()
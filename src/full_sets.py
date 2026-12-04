from pathlib import Path
import pandas as pd

ANNOTATION_PATH = Path(__file__).parent.parent / "data" / "annotation2"
SIDE_CHARACTERS = ["Rachel", "Monica", "Joey"]
SETS = ["open_coding", "double_annotation", "single_annotation"]
def main():
    for set_name in SETS:
        dfs = []
        for character in SIDE_CHARACTERS:
            file = ANNOTATION_PATH / f"{character}_{set_name}_sample.csv"
            file_df = pd.read_csv(file)
            if set_name == "single_annotation":
                file_df = file_df.iloc[:-50]
            dfs.append(file_df)
        df = pd.concat(dfs)
        df = df.sample(frac=1, random_state=42, ignore_index=True)
        df.to_csv(ANNOTATION_PATH / f"{set_name}.csv", index=False)
        print(f"{set_name} length: {len(df)}")
if __name__ == "__main__":
    main()
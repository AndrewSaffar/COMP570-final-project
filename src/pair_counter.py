from pathlib import Path
import pandas as pd

ANNOTATION_PATH = Path(__file__).resolve().parent.parent / "data" / "annotation2"
INPUT_NAME = "all_annotated_lines.csv"
OUTPUT_NAME = "pairs.csv"

def main():
    df_list = []
    df = pd.read_csv(ANNOTATION_PATH / INPUT_NAME, encoding='utf-8')
    pair_count = df[['character', 'annotation']].value_counts()
    pair_count = pair_count.reset_index(name="count")
    pair_count = pair_count.sort_values(by=["character", "annotation"], ascending=[True, True])

    print(pair_count)
    pair_count.to_csv(ANNOTATION_PATH / OUTPUT_NAME, encoding='utf-8', index=False)

if __name__ == "__main__":
    main()
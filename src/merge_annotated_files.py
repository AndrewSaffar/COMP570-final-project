from pathlib import Path
import pandas as pd


ANNOTATION_PATH = Path(__file__).resolve().parent.parent / "data" / "annotation2"
OUTPUT_NAME = "all_annotated_lines.csv"
ANON_OUTPUT_NAME = "all_annotated_lines_anon.csv"
FILES = [
    "double_annotation_resolved.csv",
    "open_coding_2.csv",
    "single_annotation_completed.csv",
]
TOPIC_MAP = {
    'relationships': 'topic_1',
    'family': 'topic_2',
    'social life and friendship': 'topic_3',
    'home, health, and daily life': 'topic_4',
    'food and travel': 'topic_5',
    'work and money': 'topic_6',
    'emotions, plans, and secrets': 'topic_7',
    'memories, observations, and comments': 'topic_8',
    'other': 'topic_9',
}
def main():
    df_list = []
    for file in FILES:            
        df = pd.read_csv(ANNOTATION_PATH / file, encoding='utf-8')
        if "open" in file:
            df = df.rename(columns={"open coding round 2": "annotation"})
        elif "double" in file:
            df = df.rename(columns={"resolved": "annotation"})
        df_list.append(df)
    output = pd.concat(df_list, ignore_index=True)
    output = output.loc[:, ['season', 'episode', 'title', 'character', 'line','length', 'annotation']]
    output["annotation_anon"] = output["annotation"].replace(TOPIC_MAP)
    output_anon = output.drop(columns="annotation") 
    output_anon.rename(columns={"annotation_anon": "annotation"})
    output = output.drop(columns="annotation_anon")
    output.to_csv(ANNOTATION_PATH / OUTPUT_NAME, encoding='utf-8', index=False)
    output_anon.to_csv(ANNOTATION_PATH / ANON_OUTPUT_NAME, encoding='utf-8', index=False)
if __name__ == "__main__":
    main()
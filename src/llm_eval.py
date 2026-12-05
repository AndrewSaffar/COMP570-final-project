import sys
import pandas as pd
from pathlib import Path
from sklearn.metrics import cohen_kappa_score, confusion_matrix, precision_score, recall_score, accuracy_score
import argparse


def compute_kappa(annotator1, annotator2):
    kappa = cohen_kappa_score(list(annotator1), list(annotator2))
    return kappa

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', type=str, default="double_annotation_llm.csv", help="CSV file to compute scores on (must be located in /data/annotation2)")
    parser.add_argument('-o', type=str, help="TXT file to save scores in (will save in /data/annotation2)")
    args = parser.parse_args()

    DATA_ANNOTATION_PATH = Path(__file__).parent.parent / "data/annotation2"
    if args.o:
        file_output = open(DATA_ANNOTATION_PATH / args.o, 'w')
        sys.stdout = file_output
    else:
        file_output = None

    df = pd.read_csv(DATA_ANNOTATION_PATH / args.i)

    gold = df["gold"].str.lower()
    llm = df["llm"].str.lower()

    accuracy = accuracy_score(gold, llm) * 100
    print(f"Accuracy: {accuracy:.2f}%")
    print('\n')

    topics = list(df['gold'].unique())
    for topic in topics:
        precision = precision_score(y_true=gold, y_pred=llm, labels=[topic], average=None, zero_division=0)[0] * 100
        recall = recall_score(y_true=gold, y_pred=llm, labels=[topic], average=None, zero_division=0)[0] * 100
        print(topic)
        print(f"Precision: {precision:.2f}%")
        print(f"Recall: {recall:.2f}%")
        print('\n')

    cm = confusion_matrix(gold, llm)
    cm_df = pd.DataFrame(
        cm,
        index=[f"Actual: {topic}" for topic in topics],
        columns=[f"Pred: {topic}" for topic in topics],
    )

    print("\n=== CONFUSION MATRIX ===")
    print(cm_df.to_string())
    
    if file_output:
        file_output.close()
        sys.stdout = sys.__stdout__

if __name__ == "__main__":
    main()
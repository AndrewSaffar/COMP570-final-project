import sys
import pandas as pd
from pathlib import Path
from sklearn.metrics import cohen_kappa_score
import argparse

def compute_agreement(annotator1, annotator2, number_of_labels):
    agreement = (annotator1 == annotator2).sum() / number_of_labels * 100
    return agreement

def compute_kappa(annotator1, annotator2):
    kappa = cohen_kappa_score(list(annotator1), list(annotator2))
    return kappa

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', type=str, default="double_annotation_completed.csv", help="CSV file to compute scores on (must be located in /data/annotation2)")
    parser.add_argument('-o', type=str, help="TXT file to save scores in (will save in /data/annotation2)")
    parser.add_argument('-a1', default="annotator_1", type=str, help="Annotator 1 column name. default: annotator_1")
    parser.add_argument('-a2', default="annotator_2", type=str, help="Annotator 2 column name. default: annotator_2")
    parser.add_argument('-g', type=str, help="Gold standard column for per-topic stats.")
    args = parser.parse_args()

    DATA_ANNOTATION_PATH = Path(__file__).parent.parent / "data/annotation2"
    gold_column = args.g
    if args.o:
        file_output = open(DATA_ANNOTATION_PATH / args.o, 'w')
        sys.stdout = file_output
    else:
        file_output = None

    df = pd.read_csv(DATA_ANNOTATION_PATH / args.i)
    annotator1_col_name = args.a1
    annotator2_col_name = args.a2
    df[annotator1_col_name] = df[annotator1_col_name].str.lower()
    df[annotator2_col_name] = df[annotator2_col_name].str.lower()

    annotator1 = df[annotator1_col_name]
    annotator2 = df[annotator2_col_name]
    print(f"NaN values for annotator 1: {annotator1.isna().sum()}")
    print(f"NaN values for annotator 2: {annotator2.isna().sum()}")
    print('\n')
    agreement = compute_agreement(annotator1, annotator2, len(df))
    print(f"Raw agreement rate: {agreement}%")
    kappa = compute_kappa(annotator1, annotator2)
    print(f"Cohen's Kappa: {kappa:.2f}")
    print('\n')

    if gold_column in df.columns:
        topics = list(df[gold_column].unique())
        print(f"NaN values for resolutions: {df[gold_column].isna().sum()}")
        for topic in topics:
            topic_df = df[df[gold_column]==topic]
            annotator1 = topic_df[annotator1_col_name]
            annotator2 = topic_df[annotator2_col_name]
            agreement = compute_agreement(annotator1, annotator2, len(topic_df))
            print(topic)
            print(f"Raw agreement rate: {agreement}% ({len(topic_df)} labels)")
            try: 
                a1_binary = (df[annotator1_col_name] == topic)
                a2_binary = (df[annotator2_col_name] == topic)
                kappa = compute_kappa(a1_binary, a2_binary)
                print(f"Cohen's Kappa: {kappa:.2f}")  
            except: 
                print(f"Error for Cohen's Kappa") 
            print('\n')
    if file_output:
        file_output.close()
        sys.stdout = sys.__stdout__

if __name__ == "__main__":
    main()

    


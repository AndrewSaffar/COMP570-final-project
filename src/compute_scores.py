import sys
import pandas as pd
from pathlib import Path
from sklearn.metrics import cohen_kappa_score
import argparse

"""
Report Cohen’s kappa alongside raw percentage agreement, separately for each of your three annotation dimensions: 
(1) in scope versus out of scope, 
(2) condition versus transaction, and 
(3) topic. 

Compute (2) and (3) only on labels both annotators placed in scope, and report how many labels that is. 
Then report Krippendorff’s alpha for each dimension with a bootstrapped 95 percent confidence interval over at least 1,000 resamples, stating the resampling unit you used and why. 
Report agreement per topic as well as overall, since an acceptable overall figure can conceal one topic on which annotators almost never agree, and that topic is usually the interesting one. 
"""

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
    args = parser.parse_args()

    DATA_ANNOTATION_PATH = Path(__file__).parent.parent / "data/annotation2"
    
    if args.o:
        file_output = open(DATA_ANNOTATION_PATH / args.o, 'w')
        sys.stdout = file_output
    else:
        file_output = None

    df = pd.read_csv(DATA_ANNOTATION_PATH / args.i)
    annotator1_col_name = args.a1
    annotator2_col_name = args.a2


    annotator1 = df[f"{annotator1_col_name}"]
    annotator2 = df[f"{annotator2_col_name}"]

    agreement = compute_agreement(annotator1, annotator2, len(df))
    print(f"Raw agreement rate: {agreement}%")
    kappa = compute_kappa(annotator1, annotator2)
    print(f"Cohen's Kappa: {kappa:.2f}")

    # topics = list(df["annotator_1"].unique())
    # for topic in topics:
    #     topic_df = df[df["adjudicator"]==topic]
    #     annotator1 = topic_df[f"{annotator1_col_name}"]
    #     annotator2 = topic_df[f"{annotator2_col_name}"]
    #     agreement = compute_agreement(annotator1, annotator2, len(topic_df))
    #     print(topic)
    #     print(f"Raw agreement rate: {agreement}% ({len(topic_df)} labels)")    

    #     try: 
    #         kappa = compute_kappa(annotator1, annotator2)
    #         print(f"Cohen's Kappa: {kappa:.2f}")  
    #     except: 
    #         print(f"Error for Cohen's Kappa") 

    if file_output:
        file_output.close()
        sys.stdout = sys.__stdout__

if __name__ == "__main__":
    main()

    


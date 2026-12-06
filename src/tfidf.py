import json
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd
import argparse

"""
Inputs csv with a line and a topic column.
Finds n words with the highest TF-IDF score for each topic.
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', type=str, required=True, help="CSV file with annotations for every line to compute TF-IDF on (must be located in /data/annotation2)")
    parser.add_argument('-l', type=str, default='line', help="Line column name. Default: 'line'")
    parser.add_argument('-t', type=str, default='annotation', help="Topic column name. Default: 'annotation'")
    parser.add_argument('-n', type=int, default=10, help="Number of words to return per topic")
    parser.add_argument('-o', type=str, help="JSON file in which to dump the output (will save in /data/annotation2). Prints to terminal if None.")
    args = parser.parse_args()
    
    data_annotation_path = Path(__file__).parent.parent / "data/annotation2"
    output_path = Path(__file__).parent.parent / 'data' / 'characterization' / args.o
    input_file = data_annotation_path / args.i

    line_col = args.l
    topic_col = args.t

    df = pd.read_csv(input_file, dtype=str, usecols=[line_col, topic_col], encoding='utf-8')
    df= df.dropna(subset=[line_col, topic_col])

    topics = df[topic_col].unique()
    documents = []
    for topic in topics:
        topic_subset = df[df[topic_col]==topic]
        document = ' '.join(topic_subset[line_col]).lower()
        documents.append(document)

    cv = CountVectorizer()
    tf = cv.fit_transform(documents).toarray().astype(float)
    feature_names = cv.get_feature_names_out()

    n_docs = tf.shape[0]
    df_counts = (tf > 0).sum(axis=0)
    idf = np.log(n_docs / df_counts)
    scores = tf * idf

    top_n_idx = (-scores).argsort(axis=1)[:, :args.n]

    output = {}
    for i, topic in enumerate(topics):
        output[topic] = [feature_names[word_idx] for word_idx in top_n_idx[i]]
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=4, ensure_ascii=False)
    else:
        print(output)

if __name__ == "__main__":
    main()
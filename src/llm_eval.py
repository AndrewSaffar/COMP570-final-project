import sys
import pandas as pd
from pathlib import Path
from sklearn.metrics import cohen_kappa_score, confusion_matrix, precision_score, recall_score, accuracy_score
import argparse
import matplotlib.pyplot as plt
import numpy as np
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

    gold = df["gold"].astype(str).str.strip().str.lower()
    llm = df["llm"].astype(str).str.strip().str.lower()

    accuracy = accuracy_score(gold, llm) * 100
    print(f"Accuracy: {accuracy:.2f}%\n")

    topics = list(df['gold'].unique())
    for topic in topics:
        precision = precision_score(y_true=gold, y_pred=llm, labels=[topic], average=None, zero_division=0)[0] * 100
        recall = recall_score(y_true=gold, y_pred=llm, labels=[topic], average=None, zero_division=0)[0] * 100
        print(topic)
        print(f"Precision: {precision:.2f}%")
        print(f"Recall: {recall:.2f}%")
        print('\n')

    topic_initials = {
        "relationships": "REL",
        "family": "FAM",
        "social life and friendship": "SLF",
        "home, health, and daily life": "HHD",
        "food and travel": "F&T",
        "work and money": "W&M",
        "emotions, plans, and secrets": "EPS",
        "memories, observations, and comments": "MOC",
        "other": "OTH",
    }
    short_labels = [topic_initials.get(topic, topic[:3].upper()) for topic in topics]
    cm = confusion_matrix(gold, llm, labels=topics)
    cm_df = pd.DataFrame(cm, index=short_labels, columns=short_labels)

    cm_df.index.name = "Actual"
    cm_df.columns.name = "Predicted"

    legend = ", ".join(
        f"{code}={topic}" for code, topic in zip(short_labels, topics)
    )
    
    print("\n=== CONFUSION MATRIX ===")
    print(f"Legend: {legend}")
    print(cm_df.to_string())

    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(cm_df.values, cmap="Blues")

    ax.set_xticks(np.arange(len(cm_df.columns)))
    ax.set_yticks(np.arange(len(cm_df.index)))
    ax.set_xticklabels(cm_df.columns, ha="right", fontsize=18, rotation=90)
    ax.set_yticklabels(cm_df.index, fontsize=18)
    ax.set_xlabel("Predicted", fontsize=18)
    ax.set_ylabel("Actual", fontsize=18)

    # Add cell counts
    for i in range(cm_df.shape[0]):
        for j in range(cm_df.shape[1]):
            val = cm_df.iloc[i, j]
            color = "white" if val > cm_df.values.max() / 2 else "black"
            ax.text(j, i, str(val), ha="center", va="center", color=color, fontsize=18)

    plt.tight_layout()
    plt.savefig(DATA_ANNOTATION_PATH / "confusion_matrix.png", dpi=300)
    plt.close(fig)

    if file_output:
        file_output.close()
        sys.stdout = sys.__stdout__

if __name__ == "__main__":
    main()
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from pathlib import Path
import textwrap

ALL_ANNOTATIONS_FILE = Path(__file__).parent.parent / "data/annotation2" / "all_annotated_lines.csv"
OUTPUT_PATH = Path(__file__).parent.parent / "data"

SEASONS = [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]
SEASONS_STR = ["1-2", "3-4", "5-6", "7-8", "9-10"]
PALETTE = [
    "#E5989B",  # Dusty Rose
    "#FFB4A2",  # Soft Peach
    "#B5838D",  # Mauve
    "#A3C4BC",  # Sage Mint
    "#9BB1FF",  # Periwinkle
    "#CDB4DB",  # Soft Lavender
    "#F4A261",  # Warm Apricot
    "#6D6875",  # Muted Plum
    "#84A59D",  # Eucalyptus
    "#F28482"   # Coral Pink
]

CHARACTERS = ["Joey", "Monica", "Rachel", "Overall"]

def plot(df, character):
    topics = df['annotation'].unique()
    if character != "Overall":
        df = df[df["character"]==character]

    totals = np.array([len(df[df['season'].isin(season)]) for season in SEASONS])

    fig, ax = plt.subplots(figsize=(8, 8), layout='constrained')
    bottoms = np.zeros(len(SEASONS))

    for i, topic in enumerate(topics):
        counts = np.array([len(df[((df['annotation']==topic) & (df['season'].isin(season)))]) for season in SEASONS])
        percentages = np.where(totals > 0, (counts / totals) * 100, 0)
        wrapped_label = textwrap.fill(str(topic), width=15)
        ax.bar(SEASONS_STR, percentages, label=wrapped_label, bottom=bottoms, color=PALETTE[i % len(PALETTE)],
)
        bottoms += percentages

    ax.set_ylabel('Percentage (%)', fontsize=18)
    ax.set_xlabel('Seasons', fontsize=18)
    fig.legend(
        loc='outside lower center',
        ncol=3,
        fontsize=16,
        frameon=False
    )

    plt.savefig(OUTPUT_PATH / f"{character.lower()}.png", dpi=300)

def main():
    
    df = pd.read_csv(ALL_ANNOTATIONS_FILE)
    for character in CHARACTERS:
        plot(df, character)

if __name__ == "__main__":
    main()
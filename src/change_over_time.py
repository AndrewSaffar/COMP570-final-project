import pandas as pd
from pathlib import Path

CHARACTERS = ["Monica", "Rachel", "Joey"]
TYPES = [
    "relationships",
    "family",
    "social life and friendship",
    "home, health, and daily life",
    "food and travel",
    "work and money",
    "emotions, plans, and secrets",
    "memories, observations, and comments"
]
FINAL_FILE = Path(__file__).resolve().parent.parent / "data/annotation2/single_annotation_completed.csv"

df = pd.read_csv(FINAL_FILE)

for character in CHARACTERS:
    character_df = df[df["character"].str.lower() == character.lower()]
    first_period = character_df[character_df["season"] <= 2]
    second_period = character_df[(character_df["season"] > 2) & (character_df["season"] <= 4)]
    third_period = character_df[(character_df["season"] > 4) & (character_df["season"] <= 6)]
    fourth_period = character_df[(character_df["season"] > 6) & (character_df["season"] <= 8)]
    fifth_period = character_df[character_df["season"] > 8]

    change_over_time = pd.DataFrame()

    periods = [
        first_period,
        second_period,
        third_period,
        fourth_period,
        fifth_period
    ]

    for i, period in enumerate(periods):
        values = period["annotation"].value_counts().rename(f"period_{i}")
        change_over_time = pd.concat([change_over_time, values], axis=1)

    with pd.option_context('display.max_columns', None):
        print(f"Change over time for {character}:")
        print(change_over_time.reindex(TYPES).fillna(0))
        print("--------------------\n")
import re
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

CHARACTERS = ["Monica", "Rachel", "Joey"]
FILTERED_FILE = Path(__file__).resolve().parent.parent / "data/friends.csv"
SAMPLE_FILE = Path(__file__).resolve().parent.parent / "data/annotation2/all_annotated_lines.csv"

def check_character(current_characters, target_character):
    characters = re.split(r",|\s+and\s+", current_characters) # For when there are multiple characters
    for character in characters:
        if character.strip().lower() == target_character.lower():
            return True
    return False

filtered_df = pd.read_csv(FILTERED_FILE)
print("Overall season breakdown: ")
for season in sorted(filtered_df["season"].unique()):
    print(f"Season {season}: {len(filtered_df[filtered_df['season'] == season])} lines.")
print("------------\n")


sample_df = pd.read_csv(SAMPLE_FILE)
print("Overall season breakdown: ")
for season in sorted(sample_df["season"].unique()):
    print(f"Season {season}: {len(sample_df[sample_df['season'] == season])} lines.")
print("------------\n")

all_lines_data = {}
all_lines_data["seasons"] = list(range(1,11))

for character in CHARACTERS:
    all_lines_data[f"filtered_{character}"] = []
    all_lines_data[f"sample_{character}"] = []

for df_name in ["filtered", "sample"]:
    for character in CHARACTERS:
        if df_name == "filtered":
            df_character = filtered_df[filtered_df["character"].apply(
                lambda current_characters: check_character(current_characters, character)
            )]
        else:
            df_character = sample_df[sample_df["character"].apply(
                lambda current_characters: check_character(current_characters, character)
            )]
        print(f"{character} season breakdown: ")
        for season in sorted(df_character["season"].unique()):
            print(f"Season {season}: {len(df_character[df_character['season'] == season])} lines.")
            all_lines_data[f"{df_name}_{character}"].append(len(df_character[df_character['season'] == season]))
        print("------------\n")

plt.rcParams['font.size'] = 12
fig, axs = plt.subplots(ncols=1, nrows=3, sharex=True)
final_line_df = pd.DataFrame(all_lines_data)
for i, character in enumerate(CHARACTERS):
    final_line_df[f"filtered_{character}"] = 100 * final_line_df[f"filtered_{character}"] / sum(final_line_df[f"filtered_{character}"])
    final_line_df[f"sample_{character}"] =  100 * final_line_df[f"sample_{character}"] / sum(final_line_df[f"sample_{character}"])

    axs[i].plot(final_line_df["seasons"], final_line_df[f"sample_{character}"], label = "sample")
    axs[i].plot(final_line_df["seasons"], final_line_df[f"filtered_{character}"], label = "filtered")
    axs[i].set_title(f"Distribution of lines for {character}")
    axs[i].legend(loc="upper left")
    axs[i].set_ylabel("Percentage of lines (%)")

fig.supxlabel("Season")
fig.tight_layout()
plt.show()
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import pandas as pd
from time import sleep
from tqdm import tqdm

load_dotenv()

DATA_DIR = Path(__file__).parent.parent / "data"
ANNOTATION_DIR = DATA_DIR / "annotation2"
CODEBOOK = (DATA_DIR / "codebooks" / "codebook2.md").read_text()
DOUBLE_ANNOTATION = ANNOTATION_DIR / 'double_annotation.csv'
GOLD = ANNOTATION_DIR / 'double_annotation_resolved.csv'
LLM_OUTPUT =  Path(__file__).parent / "double_annotation_llm.csv"
GOLD_OUTPUT = Path(__file__).parent / "gold.csv"

def llm_classify(character, line):
    client = genai.Client()
    PROMPT = f"""
        Here is a line from the show "Friends": 
        {character}: {line} 
        According to this taxonomy: {CODEBOOK}, which category does this line fit best? 
        Respond only with the category name, no quotation marks.
    """

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=PROMPT
    )
    return interaction.output_text


def main():
    df = pd.read_csv(DOUBLE_ANNOTATION)
    gold_df = pd.read_csv(GOLD)
    is_first_row = True
    for index in tqdm(df.index):
        df.loc[index, "llm"] = llm_classify(df.loc[index, "character"], df.loc[index, "line"])
        df.loc[index, "gold"] = gold_df.loc[index, "resolved"]
        df.loc[[index]].to_csv(ANNOTATION_DIR / 'double_annotation_llm.csv', encoding='utf-8', index=False, mode='a', header=is_first_row)
        is_first_row = False
        sleep(3)

if __name__ == '__main__':
    main()
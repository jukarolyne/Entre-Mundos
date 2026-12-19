# responsável pelas operações relacionadas às histórias

import json
from pathlib import Path

base_dir = Path(__file__).resolve().parents[3]
json_file = base_dir / "data" / "stories.json"

def load_stories():
    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)

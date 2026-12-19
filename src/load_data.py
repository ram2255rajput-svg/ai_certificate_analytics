"""FR-01 Source ingestion: load the raw credentials.json and report read/parse errors."""
import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "credentials.json"


def load_raw_json(path=RAW_PATH):
    """Return the parsed JSON (dict). The raw file is only read, never modified (NFR-05)."""
    path = Path(path)
    try:
        # utf-8 explicitly: the profiling notebook had to repair "â€™"-style
        # characters because the file was read with the Windows default encoding.
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"Source file not found: {path}. Place credentials.json in data/raw/.")
    except json.JSONDecodeError as e:
        raise ValueError(f"credentials.json could not be parsed: {e}") from e


def load_dataframe(path=RAW_PATH):
    """Same as the notebook: raw = json.load(f); df = pd.DataFrame(raw['records'])."""
    raw = load_raw_json(path)
    return pd.DataFrame(raw["records"])


if __name__ == "__main__":
    df = load_dataframe()
    print(f"Loaded {df.shape[0]} records, {df.shape[1]} fields")

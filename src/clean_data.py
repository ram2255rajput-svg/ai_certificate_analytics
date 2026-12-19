"""FR-05 / FR-07 Data cleaning. Every transformation below is the one used in the notebooks,
in the same order. Raw data is never modified on disk (NFR-05)."""
import json
from pathlib import Path

import pandas as pd

from load_data import PROJECT_ROOT, load_dataframe

PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "credentials_cleaned.csv"


def clean_credentials(df):
    """Apply the cleaning steps from 01_data_profiling.ipynb. Returns a new DataFrame."""
    df = df.copy()

    # text standardisation
    df["id"] = df["id"].str.strip()
    df["name"] = df["name"].str.strip()
    df["prerequisites"] = df["prerequisites"].str.strip().str.replace({"donâ€™t": "don’t", "3â€“4": "3-4", "1â€“2": "1-2", "organizationâ€™s": "organization’s"}, regex=False)
    df["passing_score"] = df["passing_score"].str.replace("â€“", "–")
    df["renewal"] = df["renewal"].str.replace("â€™", "’", regex=False)

    # price list-of-dicts -> list columns (original `price` column is kept)
    for col in ["label", "amount", "currency", "billing", "region_note"]:
        df[col] = df["price"].apply(
            lambda x: [i.get(col) for i in x] if isinstance(x, list) else None
        )

    # dates
    df["launch_date"] = pd.to_datetime(df["launch_date"])
    df["retirement_date"] = pd.to_datetime(
        df["retirement_date"],
        format="mixed",
        errors="coerce",  # invalid dates become NaT
    )
    df["launch_year"] = df["launch_date"].dt.year
    df["retirement_year"] = df["retirement_date"].dt.year
    df["last_checked"] = pd.to_datetime(df["last_checked"])
    df["last_changed"] = pd.to_datetime(df["last_changed"])
    return df


def build_prices(df):
    """One row per (credential, price option) with numeric amount; currency is kept separate (FR-07)."""
    prices = (
        df[["id", "name", "issuer", "kind", "amount", "currency"]]
        .explode(["amount", "currency"])
        .dropna(subset=["amount", "currency"])
        .reset_index(drop=True)
    )
    prices["amount"] = pd.to_numeric(prices["amount"], errors="coerce")
    return prices


def build_question_data(df):
    """Split question_count {min, max} into numeric min_questions / max_questions."""
    question_data = df[["kind", "level", "question_count"]].copy()
    question_data["min_questions"] = question_data["question_count"].apply(
        lambda x: x.get("min") if isinstance(x, dict) else None
    )
    question_data["max_questions"] = question_data["question_count"].apply(
        lambda x: x.get("max") if isinstance(x, dict) else None
    )
    return question_data


def save_cleaned(df, path=PROCESSED_PATH):
    """Write the analysis-ready CSV. List/dict columns are stored as JSON text so nothing is lost."""
    out = df.copy()
    for col in out.columns:
        if out[col].map(lambda v: isinstance(v, (list, dict))).any():
            out[col] = out[col].map(lambda v: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(path, index=False, encoding="utf-8-sig")
    return path


if __name__ == "__main__":
    cleaned = clean_credentials(load_dataframe())
    print("Saved:", save_cleaned(cleaned))

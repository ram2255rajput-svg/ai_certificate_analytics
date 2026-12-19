"""FR-02 / FR-04 / data quality rules (SRS 8.1). Checks flag problems; they never overwrite data."""
import pandas as pd

EXPECTED_FIELDS = [
    "id", "name", "issuer", "issuer_name", "family", "kind", "level", "exam_code",
    "credential_code", "eligibility", "prerequisites", "price", "delivery_modes",
    "proctoring", "exam_length_minutes", "question_count", "passing_score",
    "validity_months", "no_expiry", "renewal", "languages", "status", "launch_date",
    "retirement_date", "replaced_by", "replaces", "official_prep", "source_urls",
    "last_checked", "last_changed", "url",
]


def validate_schema(df):
    """FR-02: report missing / unexpected fields."""
    missing = [c for c in EXPECTED_FIELDS if c not in df.columns]
    unexpected = [c for c in df.columns if c not in EXPECTED_FIELDS]
    return {"records": len(df), "fields": df.shape[1], "missing_fields": missing, "unexpected_fields": unexpected}


def check_duplicates(df):
    """FR-04: duplicate ids, duplicate names, exact duplicate rows (same checks as the notebook)."""
    return {
        "duplicate_ids": int(df["id"].duplicated().sum()),
        "missing_ids": int(df["id"].isna().sum()),
        "missing_names": int(df["name"].isna().sum()),
        "duplicate_names": int(df["name"].duplicated().sum()),
        "exact_duplicate_rows": int(df.astype(str).duplicated().sum()),
    }


def check_lifecycle(df, as_of="2026-12-18"):
    """Lifecycle consistency checks from the 'REPORT 24 QUESTIONS' section."""
    return {
        # 1. Retired but retirement date missing
        "retired_without_retirement_date": df[(df["status"] == "retired") & (df["retirement_date"].isna())],
        # 2. Launch date is after retirement date
        "launch_after_retirement": df[df["launch_date"] > df["retirement_date"]],
        # 3. Announced but launch date has passed
        "announced_but_launch_passed": df[(df["status"] == "announced") & (df["launch_date"] < as_of)],
    }


def missing_percentages(df):
    """Q22: missing-value percentage per field."""
    return (df.isnull().mean() * 100).sort_values(ascending=False)


if __name__ == "__main__":
    from load_data import load_dataframe
    d = load_dataframe()
    print(validate_schema(d))
    print(check_duplicates(d))

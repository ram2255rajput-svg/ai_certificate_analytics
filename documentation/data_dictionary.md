# Data Dictionary – credentials.json

Source: AI Course Check, CC BY 4.0. 77 records, 31 fields. **Null = not stated in the source** (not zero, not free, not "no expiry").
Types are as observed in the profiling notebook (`df.info()`); non-null counts are of 77.

| # | Field | Raw type | Non-null | Description / treatment |
|---|---|---|---|---|
| 1 | id | text | 77 | Unique credential identifier; whitespace stripped |
| 2 | name | text | 77 | Credential name; whitespace stripped |
| 3 | issuer | text | 77 | Issuer key |
| 4 | issuer_name | text | 77 | Issuer display name |
| 5 | family | text | 62 | Credential family |
| 6 | kind | text | 77 | exam / course-certificate / microcredential / assessment |
| 7 | level | text | 37 | Credential level (no agreed definition yet) |
| 8 | exam_code | text | 33 | Exam code |
| 9 | credential_code | text | 15 | Credential code |
| 10 | eligibility | text | 31 | Eligibility text |
| 11 | prerequisites | text | 48 | Prerequisites; encoding repaired (`â€™`, `â€“`) |
| 12 | price | list of dicts | 59 | Keys: label, amount, currency, billing, tax, region_note. Original kept |
| 13 | delivery_modes | list | 47 | Delivery modes (explode for counts) |
| 14 | proctoring | text | 40 | Proctoring method |
| 15 | exam_length_minutes | float | 38 | Stated exam duration |
| 16 | question_count | dict {min, max} | 24 | Split into min_questions / max_questions |
| 17 | passing_score | text | 28 | Mixed scales (e.g. 700, 65%, "44 of 62", Pass/Fail) – not comparable |
| 18 | validity_months | float | 41 | Stated validity |
| 19 | no_expiry | boolean | 2 | Explicit no-expiry flag |
| 20 | renewal | text | 25 | Renewal requirement; encoding repaired |
| 21 | languages | list | 46 | Languages |
| 22 | status | text | 77 | active / retired / announced / beta / transitioning / pilot |
| 23 | launch_date | text -> datetime | 2 | Parsed with `pd.to_datetime` |
| 24 | retirement_date | text -> datetime | 6 | Parsed (mixed formats, invalid -> NaT) |
| 25 | replaced_by | text | 1 | Id of successor credential |
| 26 | replaces | list | 77 | Ids of predecessor credentials (list in every record) |
| 27 | official_prep | text | 12 | Official preparation resource |
| 28 | source_urls | list | 77 | Source URLs |
| 29 | last_checked | text -> datetime | 77 | Date the record was checked |
| 30 | last_changed | text -> datetime | 16 | Date the record last changed |
| 31 | url | text | 77 | Credential page URL |

## Derived fields (added during cleaning)

| Field | Origin | Note |
|---|---|---|
| label, amount, currency, billing, region_note | `price` | One list per credential; original `price` retained |
| launch_year, retirement_year | launch_date, retirement_date | Year only |
| prices (table) | `price` exploded | One row per price option; amount numeric; currencies never merged (FR-07) |
| min_questions, max_questions | question_count | Numeric |
| completeness, completeness_10 | notebook 03 | % of non-null fields / % of 10 analysis fields stated |

## Cleaning log

1. Strip whitespace from `id`, `name`, `prerequisites`.
2. Repair mojibake in `prerequisites`, `passing_score`, `renewal`.
3. Expand `price` into list columns; build numeric `prices` table.
4. Parse `launch_date`, `retirement_date`, `last_checked`, `last_changed` to datetime.
5. Add `launch_year`, `retirement_year`.
6. No rows dropped; nulls preserved.

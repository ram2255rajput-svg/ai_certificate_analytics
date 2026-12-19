# Client Requirements (from SRS v1.0)

**Project:** AI Certifications & Credentials – EDA, BI and Dashboarding | **Prepared by:** Qubinaire Services Private Limited

## Business objectives
- Clean, documented, analysis-ready dataset
- Distribution by issuer, kind, level, status
- Compare prices and exam characteristics where comparable
- Find missing, inconsistent, duplicated or outdated information
- Explore lifecycle: launch, retirement, replacement
- Interactive filtering and comparison
- Evidence-based observations and recommendations

## Functional requirements
FR-01 Source ingestion | FR-02 Schema validation | FR-03 Data profiling | FR-04 Duplicate checks | FR-05 Data cleaning |
FR-06 Missing-value treatment | FR-07 Price handling (keep currency, convert only if justified) | FR-08 Descriptive analysis |
FR-09 Comparative analysis | FR-10 Exam analysis | FR-11 Lifecycle analysis | FR-12 Visualisation | FR-13 Dashboard filters | FR-14 Export and reporting

## Non-functional requirements
NFR-01 Usability | NFR-02 Performance | NFR-03 Reliability | NFR-04 Maintainability | NFR-05 Raw data retained unchanged |
NFR-06 Transparency (denominators, missing data, currency) | NFR-07 Portability | NFR-08 Attribution (AI Course Check, CC BY 4.0)

## Dashboard (Power BI, 5 pages)
1. Executive Overview 2. Pricing Analysis 3. Exam Analysis 4. Credential Lifecycle 5. Credential Explorer
Global filters: issuer, kind, level, status, family, currency, delivery mode.
Rules: show record counts, no mixing of unconverted currencies, show missing-data coverage, accessible design.

## Deliverables
1 Source assessment | 2 Cleaned dataset | 3 Data dictionary | 4 Cleaning script | 5 EDA notebook | 6 Statistical summary |
7 Visualisation pack | 8 Power BI dashboard | 9 Insights report (PDF) | 10 Presentation (PPTX) | 11 Handover

## Acceptance criteria
- Source JSON loads; record and field counts documented
- All transformations documented, original retained
- Duplicate and missing-value checks reported
- Key metrics reconcile with the cleaned dataset
- Price comparisons keep currencies separate
- Dashboard filters and navigation work as agreed
- Charts have labels, units and sample sizes
- Client records acceptance or outstanding changes

## Client answers (to be filled in with owner and approval date)

| Area | Question | Answer | Owner | Date |
|---|---|---|---|---|
| Business | Which decision should the analysis support? | | | |
| Data | Is credentials.json the complete source? | | | |
| Pricing | Original currencies or one reporting currency? | | | |
| Exam | Are retired/beta/announced credentials shown on the main dashboard? | | | |
| Dashboard | Power BI confirmed? Mandatory filters? | | | |
| Delivery | Delivery date and approver? | | | |

Full question list: `AI_Certifications_Data_Analysis_SRS.pdf`, section 7.

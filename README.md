# Healthcare Claims ETL Pipeline

A Pure Python ETL pipeline for processing healthcare insurance claims
from Cairo and Fayoum clinics.

## Project Overview

The pipeline extracts healthcare claims and insurance policies,
cleans and validates the data, applies insurance business rules,
and generates structured output files.

## Project Structure

```text
healthcare-claims-etl/
├── data/
│   ├── raw/
│   │   ├── clinic_cairo-v2.csv
│   │   ├── clinic_fayoum-v2.csv
│   │   └── insurance_policies.json
│   └── output/
│       ├── approved_claims.csv
│       ├── rejected_claims.csv
│       └── clinic_summary.json
├── tests/
│   └── test_pipeline.py
├── cleaning.py
├── extraction.py
├── transformation.py
├── loading.py
├── healthcare_etl.py
├── test_cleaning.py
├── project_requirements.md
└── README.md


# Healthcare Claims ETL Pipeline

## 1. Project Overview

A Pure Python ETL pipeline that processes healthcare insurance claims
from Cairo and Fayoum clinics using insurance policy data.

The pipeline extracts, cleans, validates, transforms, and loads
healthcare claims into structured output files.

## 2. Project Structure

```text
healthcare-claims-etl/
├── data/
│   └── raw/
├── output/
├── tests/
│   └── test_pipeline.py
├── extraction.py
├── cleaning.py
├── transformation.py
├── loading.py
├── healthcare_etl.py
├── project_requirements.md
├── README.md
└── .gitignore
```

## 3. Team Responsibilities

### Member 1:essam sayed – Team Lead & Integration Engineer
- Manage project structure and integration.
- Coordinate interfaces between team members.
- Implement `run_pipeline(base_dir)`.
- Maintain README and project requirements.
- Perform integration testing.

### Member 2:Yousef – Extraction & Policies
- Read clinic CSV files.
- Read insurance policies JSON.
- Extract raw claims and policy information.

### Member 3:Mohamed Atef – Cleaning & Validation
- Clean patient names and test codes.
- Parse and validate claim costs.
- Provide reusable cleaning functions.

### Member 4:Mohamed Hussein – Transformation
- Apply insurance eligibility rules.
- Detect duplicate claims.
- Calculate insurer and patient payments.
- Separate approved and rejected claims.

### Member 5:Somaia Mohammed – Loading & Reporting
- Save approved and rejected claims.
- Generate pipeline summary.
- Export results to CSV and JSON.

## 4. Function Interfaces

### extraction.py

```python
def load_policies(json_path):
    """
    Returns:
        active_tiers, coverage_rates, max_limit
    """

def extract_claims(raw_dir):
    """
    Returns:
        list of claim dictionaries
    """
```

### cleaning.py

```python
def clean_name(name):
    pass

def clean_code(code):
    pass

def parse_positive_cost(cost):
    pass
```

### transformation.py

```python
def transform_claims(
    raw_rows,
    active_tiers,
    coverage_rates,
    max_limit
):
    """
    Returns:
        approved, rejected
    """
```

### loading.py

```python
def load_outputs(approved, rejected, out_dir):
    """
    Returns:
        summary dictionary
    """
```

### healthcare_etl.py

```python
def run_pipeline(base_dir):
    """
    Runs the complete ETL pipeline.

    Returns:
        summary dictionary
    """
```

## 5. Business Rules

- Gold coverage rate: 90%.
- Silver coverage rate: 75%.
- Basic coverage rate: 50%.
- Maximum eligible claim cost: 3000.
- Patient payment is the remaining amount after insurer coverage.
- Duplicate claims must be detected using:
  `(patient_id, test_code, date)`.

## 6. Integration Guidelines

- All team members must follow the agreed function interfaces.
- Use consistent dictionary keys across modules.
- Avoid duplicating cleaning and validation logic.
- Keep business logic separate from file input/output operations.
- Test individual modules before integration.
- Report interface changes to the Team Lead before implementing them.

## 7. Testing

The complete pipeline should be tested using the provided clinic data.

Tests should cover:
- Valid claims.
- Invalid insurance policies.
- Invalid or non-positive costs.
- Claims exceeding the maximum limit.
- Duplicate claims.
- Correct insurer and patient payment calculations.
- Output file generation.

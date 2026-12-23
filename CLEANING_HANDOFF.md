# Mohamed Atef Handoff: Cleaning and Validation Helpers

**Project:** Healthcare Claims ETL Pipeline  
**Owner:** Mohamed Atef  
**Recipient:** Member 4, Transformation Engineer

## Contents
- `cleaning.py`: six reusable Python functions. Import this file in transformation code.
- `test_cleaning.py`: 22 `assert` checks; run separately. (It uses only standard Python.)
- `MEMBER3_HANDOFF.md`: this integration contract.


## Test it

Put these three files in the same folder. In that directory run: test_cleaning.py

Expected message: `All Member 3 cleaning and validation tests passed!`


## Function contracts

| Function | Input | Return / behavior |
|---|---|---|
| `clean_name(raw)` | Patient name **string** | Trim/collapse spaces, title case |
| `clean_code(raw)` | ID/code **string** | Trim and uppercase |
| `parse_positive_cost(cost)` | Cost **string** | Positive `float`, otherwise `None` for invalid text, zero or negative |
| `validate_patient(patient_id, active_tiers)` | ID string, dictionary of **active patients only** | `bool`; cleans ID before lookup |
| `validate_max_cost(cost, max_limit)` | **Previously validated positive float**, numeric limit | `bool` (`cost <= max_limit`) |
| `create_claim_key(patient_id, test_code, date)` | ID, test code, date **strings** | `(NORMALIZED_ID, NORMALIZED_CODE, date)` tuple |

`active_tiers` is produced by Member 2's `load_policies()` logic. These helpers do not load policies, read files, track duplicates, compute payments, or create output files.

## Integration recipe for Member 4

```python
from cleaning import (clean_name, clean_code, parse_positive_cost,
                      validate_patient, validate_max_cost, create_claim_key)

# Example values from a row read by Member 2
row = {"patient_id": " p001 ", "patient_name": "  ahmed   hassan ",
       "test_code": " cbc ", "cost": "250.00", "date": "2026-12-15"}
active_tiers = {"P001": "GOLD"}  # Example only; get real tiers from Member 2
max_limit = 3000.0             # Example only; get real value from policies JSON

patient_id = clean_code(row["patient_id"])
patient_name = clean_name(row["patient_name"])
test_code = clean_code(row["test_code"])

# Required rejection priority: insurance -> cost -> max limit -> duplicate.
if not validate_patient(patient_id, active_tiers):
    reason = "uninsured or inactive policy"
else:
    cost = parse_positive_cost(row["cost"])
    if cost is None:
        reason = "invalid or non-positive cost"
    elif not validate_max_cost(cost, max_limit):
        reason = f"exceeds max limit ({max_limit})"
    else:
        claim_key = create_claim_key(patient_id, test_code, row["date"])
        # Member 4 checks claim_key against a shared set across all clinic rows.
        # If unseen: add key, calculate payment and approve.
        # If seen: reject as 'duplicate claim for same test and date'.
```

**Important integration conditions:**
1. Call `parse_positive_cost()` **before** `validate_max_cost()`; do not compare `None` against a number.
2. `active_tiers` must contain only active policy holders. An inactive patient must not be present.
3. `create_claim_key()` only creates a tuple; it does **not** detect duplicates by itself. Member 4 handles the `seen_claims` set. Add keys only after insurance/cost/limit validation passes.
4. Deduplicate across all clinics using a **single** set; processing order should be deterministic.
5. The rejection reasons and priority inside `transform_claims()` must match the capstone brief.
6. This module intentionally does **not** hardcode insurance coverage rates or claim maximums.


## Handoff checklist
- [x] Three required cleaning functions implemented.
- [x] Three agreed validation helpers implemented.
- [x] Tests moved into a separate runnable file; imports do not run tests.
- [x] Required project assertions and additional helper assertions included.
- [ ] Member 4 confirms functions import and uses them in `transform_claims()`.
- [ ] Team tests the full pipeline on the chosen data fixture.

**Contribution boundary:** This package is ready for Member 4's review and integration. It is not a completed ETL pipeline.

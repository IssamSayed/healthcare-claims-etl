
from cleaning import (
    clean_name,
    clean_code,
    parse_positive_cost,
    validate_patient,
    validate_max_cost,
    create_claim_key
)


def is_duplicate(claim_key, seen_claims):

    if claim_key in seen_claims:
        return True
    else:
        seen_claims.add(claim_key)
        return False


def transform_claims(raw_rows, active_tiers, coverage_rates, max_limit):

    seen_claims = set()
    approved, rejected = [], []

    for row in raw_rows:

        patient_id = clean_code(row["patient_id"])
        claim_id = clean_code(row["claim_id"])
        cost = parse_positive_cost(row["cost"])

        # 1. Validate patient
        if not validate_patient(patient_id, active_tiers):

            rejected.append({
                "claim_id": claim_id,
                "clinic": row["clinic"],
                "reason": "patient_not_active"
            })

        # 2. Validate cost
        elif cost is None:

            rejected.append({
                "claim_id": claim_id,
                "clinic": row["clinic"],
                "reason": "invalid_cost"
            })

        # 3. Validate maximum cost
        elif not validate_max_cost(cost, max_limit):

            rejected.append({
                "claim_id": claim_id,
                "clinic": row["clinic"],
                "reason": "cost_too_high"
            })

        # 4. Check duplicate claims
        elif is_duplicate(
            create_claim_key(
                patient_id,
                row["test_code"],
                row["date"]
            ),
            seen_claims
        ):

            rejected.append({
                "claim_id": claim_id,
                "clinic": row["clinic"],
                "reason": "duplicate_claim"
            })

        # 5. Approve claim
        else:

            insurance_tier = active_tiers[patient_id]

            insurer_pays = (
                cost * coverage_rates[insurance_tier]
            )

            patient_pays = cost - insurer_pays

            approved.append({
                "claim_id": claim_id,
                "patient_id": patient_id,
                "patient_name": clean_name(row["patient_name"]),
                "test_code": clean_code(row["test_code"]),
                "cost": cost,
                "date": row["date"],
                "clinic": row["clinic"],
                "insurance_tier": insurance_tier,
                "insurer_pays": insurer_pays,
                "patient_pays": patient_pays
            })

    return approved, rejected

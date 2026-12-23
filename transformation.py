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

    seen_claims.add(claim_key)
    return False


def transform_claims(raw_rows, active_tiers, coverage_rates, max_limit):

    seen_claims = set()
    approved = []
    rejected = []

    for row in raw_rows:

        patient_id = clean_code(row["patient_id"])
        claim_id = clean_code(row["claim_id"])
        test_code = clean_code(row["test_code"])
        cost = parse_positive_cost(row["cost"])

        # 1. Validate patient
        if not validate_patient(patient_id, active_tiers):

            rejected.append(
                (
                    claim_id,
                    row["clinic"],
                    "uninsured or inactive policy"
                )
            )

        # 2. Validate cost
        elif cost is None:

            rejected.append(
                (
                    claim_id,
                    row["clinic"],
                    "invalid or non-positive cost"
                )
            )

        # 3. Validate maximum cost
        elif not validate_max_cost(cost, max_limit):

            rejected.append(
                (
                    claim_id,
                    row["clinic"],
                    f"exceeds max limit ({max_limit})"
                )
            )

        # 4. Check duplicate claims
        elif is_duplicate(
            create_claim_key(
                patient_id,
                test_code,
                row["date"]
            ),
            seen_claims
        ):

            rejected.append(
                (
                    claim_id,
                    row["clinic"],
                    "duplicate claim for same test and date"
                )
            )

        # 5. Approve claim
        else:

            insurance_tier = active_tiers[patient_id]
            coverage_rate = coverage_rates[insurance_tier]

            insurer_pays = round(
                cost * coverage_rate,
                2
            )

            patient_pays = round(
                cost - insurer_pays,
                2
            )

            approved.append(
                {
                    "claim_id": claim_id,
                    "patient_id": patient_id,
                    "patient_name": clean_name(row["patient_name"]),
                    "test_code": test_code,
                    "cost": cost,
                    "date": row["date"],
                    "clinic": row["clinic"],
                    "insurance_tier": insurance_tier,
                    "insurer_pays": insurer_pays,
                    "patient_pays": patient_pays
                }
            )

    return approved, rejected

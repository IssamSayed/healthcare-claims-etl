
import csv
import json
from pathlib import Path


def load_outputs(approved, rejected, out_dir: Path):

    # 1. Create output directory
    out_dir.mkdir(parents=True, exist_ok=True)

    # 2. Save approved claims into CSV
    approved_file = out_dir / "approved_claims.csv"

    approved_fields = [
        "claim_id",
        "patient_id",
        "patient_name",
        "test_code",
        "cost",
        "date",
        "clinic",
        "insurance_tier",
        "insurer_pays",
        "patient_pays"
    ]

    with open(approved_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=approved_fields
        )

        writer.writeheader()
        writer.writerows(approved)

    # 3. Save rejected claims into CSV
    rejected_file = out_dir / "rejected_claims.csv"

    rejected_fields = [
        "claim_id",
        "clinic",
        "reason"
    ]

    with open(rejected_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=rejected_fields
        )

        writer.writeheader()
        writer.writerows(rejected)

    # 4. Calculate unique patients
    unique_patients = {
        claim["patient_id"] for claim in approved
    }

    # 5. Calculate unique tests
    unique_tests = sorted({
        claim["test_code"] for claim in approved
    })

    # 6. Calculate insurer payments by clinic
    payout_by_clinic = {}

    for claim in approved:

        clinic = claim["clinic"]
        payment = claim["insurer_pays"]

        payout_by_clinic[clinic] = (
            payout_by_clinic.get(clinic, 0) + payment
        )

    # 7. Round clinic totals
    payout_by_clinic = {
        clinic: round(total, 2)
        for clinic, total in payout_by_clinic.items()
    }

    # 8. Calculate total payout
    total_payout = round(
        sum(payout_by_clinic.values()), 2
    )

    # 9. Build summary
    summary = {
        "total_approved": len(approved),
        "total_rejected": len(rejected),
        "unique_patients_served": len(unique_patients),
        "unique_tests_performed": unique_tests,
        "insurer_payout_by_clinic": payout_by_clinic,
        "total_insurer_payout": total_payout
    }

    # 10. Save summary into JSON
    summary_file = out_dir / "clinic_summary.json"

    with open(summary_file, "w", encoding="utf-8") as file:

        json.dump(
            summary,
            file,
            indent=4
        )

    # 11. Return summary
    return summary

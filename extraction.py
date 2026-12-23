import csv
import json
from pathlib import Path


def load_policies(json_path: Path):

    try:
        with json_path.open("r", encoding="utf-8") as file:
            policies_data = json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Policy file not found: {json_path}"
        )

    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON format in insurance policy file."
        )

    coverage_rates = policies_data["coverage_rates"]

    max_limit = float(policies_data["max_claim_limit"])

    active_tiers = {}

    for policy in policies_data["policies"]:

        if policy["active"] is True:
            patient_id = policy["patient_id"]
            tier = policy["tier"]

            active_tiers[patient_id] = tier

    return active_tiers, coverage_rates, max_limit


def extract_claims(raw_dir: Path):

    all_claims = []

    csv_files = sorted(raw_dir.glob("clinic_*.csv"))

    for file_path in csv_files:

        clinic_name = (
            file_path.stem
            .replace("clinic_", "")
            .split("-")[0]
            .title()
        )

        with file_path.open(
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                row["clinic"] = clinic_name

                all_claims.append(row)

    return all_claims

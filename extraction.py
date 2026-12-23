import csv
import json
from pathlib import Path


# Define project paths
BASE_DIR = Path(
    r"C:\Users\somai\Downloads\Telegram Desktop\Mini-Pipline Project\Mini-Pipline Project"
)

RAW_DIR = BASE_DIR / "data" / "raw"

POLICY_PATH = RAW_DIR / "insurance_policies.json"


def load_policies():

    try:
        with POLICY_PATH.open("r", encoding="utf-8") as file:
            policies_data = json.load(file)

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Policy file not found: {POLICY_PATH}"
        )

    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON format in insurance policy file."
        )

    # Extract coverage rates
    coverage_rates = policies_data["coverage_rates"]

    # Extract maximum claim limit
    max_limit = float(policies_data["max_claim_limit"])

    # Extract active patients only
    active_tiers = {}

    for policy in policies_data["policies"]:

        if policy["active"] is True:
            patient_id = policy["patient_id"]
            tier = policy["tier"]

            active_tiers[patient_id] = tier

    return active_tiers, coverage_rates, max_limit


def extract_claims():

    all_claims = []

    # Find all clinic CSV files
    csv_files = sorted(RAW_DIR.glob("clinic_*.csv"))

    for file_path in csv_files:

        # Extract clinic name from filename
        clinic_name = (
            file_path.stem
            .replace("clinic_", "")
            .split("-")[0]
            .title()
        )

        # Open and read CSV file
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

# EXECUTE EXTRACTION

active_tiers, coverage_rates, max_limit = load_policies()
claims = extract_claims()

print(claims)

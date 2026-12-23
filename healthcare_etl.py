from pathlib import Path

from extraction import load_policies, extract_claims
from transformation import transform_claims
from loading import load_outputs

def run_pipeline(base_dir):

    base_dir = Path(base_dir)

    # 1. Extraction
    policy_path = base_dir / "data" / "raw" / "insurance_policies.json"
    raw_dir = base_dir / "data" / "raw"

    active_tiers, coverage_rates, max_limit = load_policies(
        policy_path
    )

    raw_rows = extract_claims(raw_dir)

    print("Extraction completed!")

    # 2. Transformation
    approved, rejected = transform_claims(
        raw_rows,
        active_tiers,
        coverage_rates,
        max_limit
    )

    print("Transformation completed!")

    # 3. Loading
    output_dir = base_dir / "data" / "output"

    summary = load_outputs(
        approved,
        rejected,
        output_dir
    )

    print("Loading completed!")

    return summary


if __name__ == "__main__":

    base_dir = Path(__file__).resolve().parent

    summary = run_pipeline(base_dir)

    print("Summary:")
    print(summary)

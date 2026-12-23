
from pathlib import Path

from extraction import load_policies, extract_claims, BASE_DIR
from transformation import transform_claims
from loading import load_outputs


def main():

    # 1. Extraction
    active_tiers, coverage_rates, max_limit = load_policies()

    raw_rows = extract_claims()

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
    output_dir = BASE_DIR / "data" / "output"

    summary = load_outputs(
        approved,
        rejected,
        output_dir
    )

    print("Loading completed!")
    print("Summary:")
    print(summary)


if __name__ == "__main__":
    main()

from pathlib import Path
from cleaning import clean_name, clean_code, parse_positive_cost
from extraction import load_policies, extract_claims
from transformation import transform_claims
from loading import load_outputs


def run_pipeline(base_dir):
    base_dir = Path(base_dir)
    raw_dir = base_dir / "data" / "raw"

    # 1. Extraction
    tiers, rates, limit = load_policies(
        raw_dir / "insurance_policies.json"
    )
    rows = extract_claims(raw_dir)

    # 2. Transformation
    approved, rejected = transform_claims(
        rows,
        tiers,
        rates,
        limit
    )

    # 3. Loading
    return load_outputs(
        approved,
        rejected,
        base_dir / "output"
    )

if __name__ == "__main__":
    summary = run_pipeline(Path(__file__).resolve().parent)

    assert clean_name("  ahmed   hassan ") == "Ahmed Hassan"
    assert clean_code(" cbc ") == "CBC"
    assert parse_positive_cost("250.50") == 250.5
    assert parse_positive_cost("-10") is None
    assert parse_positive_cost("abc") is None

    assert summary["total_approved"] == 23
    assert summary["total_rejected"] == 17
    assert summary["total_insurer_payout"] == 9733.0

    print("All ETL pipeline tests passed!")
    print(summary)

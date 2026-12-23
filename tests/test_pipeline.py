from pathlib import Path

from healthcare_etl import run_pipeline


def test_pipeline():

    base_dir = Path(__file__).resolve().parent.parent

    summary = run_pipeline(base_dir)

    assert summary["total_approved"] == 23
    assert summary["total_rejected"] == 17

    assert summary["unique_patients_served"] == 5

    assert len(summary["unique_tests_performed"]) == 10

    assert summary["insurer_payout_by_clinic"]["Cairo"] == 5615.0
    assert summary["insurer_payout_by_clinic"]["Fayoum"] == 4118.0

    assert summary["total_insurer_payout"] == 9733.0

    assert (
        base_dir / "data" / "output" / "approved_claims.csv"
    ).exists()

    assert (
        base_dir / "data" / "output" / "rejected_claims.csv"
    ).exists()

    assert (
        base_dir / "data" / "output" / "clinic_summary.json"
    ).exists()


if __name__ == "__main__":
    test_pipeline()

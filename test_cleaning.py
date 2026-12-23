#===============================================================================================
#   TESTING
#===============================================================================================

from cleaning import (clean_name, clean_code, parse_positive_cost,
                      validate_patient, validate_max_cost, create_claim_key)


def run_tests():
    active_tiers = {"P001": "GOLD", "P002": "SILVER"}

    # Required project assertions
    assert clean_name("  ahmed   hassan ") == "Ahmed Hassan"
    assert clean_code(" cbc ") == "CBC"
    assert parse_positive_cost("250.50") == 250.5
    assert parse_positive_cost("-10") is None
    assert parse_positive_cost("abc") is None

    # Additional name/code cases
    assert clean_name(" SARA MAHMOUD ") == "Sara Mahmoud"
    assert clean_name("tarek  nabil") == "Tarek Nabil"
    assert clean_code(" vit_d ") == "VIT_D"
    assert clean_code(" p001 ") == "P001"

    # Cost parser
    assert parse_positive_cost("0") is None
    assert parse_positive_cost("-50") is None
    assert parse_positive_cost("N/A") is None
    assert parse_positive_cost(" 600.00 ") == 600.0

    # Patient eligibility (active_tiers must contain only active policies)
    assert validate_patient("P001", active_tiers) is True
    assert validate_patient("P099", active_tiers) is False
    assert validate_patient(" p001 ", active_tiers) is True

    # Max cost (call only with already validated positive numbers)
    assert validate_max_cost(250, 3000) is True
    assert validate_max_cost(3000, 3000) is True
    assert validate_max_cost(3200, 3000) is False

    # Deduplication key
    assert create_claim_key("p001", "cbc", "2026-12-15") == ("P001", "CBC", "2026-12-15")
    assert create_claim_key(" P002 ", " vit_d ", "2026-12-16") == ("P002", "VIT_D", "2026-12-16")
    assert create_claim_key("P001", "CBC", "2026-12-15") == create_claim_key(" p001 ", " cbc ", "2026-12-15")


if __name__ == "__main__":
    run_tests()
    print("All Member 3 cleaning and validation tests passed!")


#===============================================================================================
#   CLEANING FUNCTIONS
#===============================================================================================


def clean_name(raw):
    full_name = raw.strip().split()
    return " ".join(full_name).title()


def clean_code(raw):
    return raw.strip().upper()


def parse_positive_cost(cost):
    try:
        clean_cost = float(cost.strip())
        if clean_cost > 0:
            return clean_cost
    except ValueError:
        return None
    return None


#===============================================================================================
#   VALIDATION FUNCTIONS
#===============================================================================================

def validate_patient(patient_id, active_tiers):
    return clean_code(patient_id) in active_tiers


def validate_max_cost(cost, max_limit):
    # Member 4 must call this only after parse_positive_cost returned a float.
    return cost <= max_limit


def create_claim_key(patient_id, test_code, date):
    return (clean_code(patient_id), clean_code(test_code), date)

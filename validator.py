MANDATORY_FIELDS = [
    "policy_number",
    "insured_name",
    "date_of_loss",
    "description"
]


def find_missing(fields):
    return [field for field in MANDATORY_FIELDS if not fields.get(field)]
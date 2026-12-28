def normalize_gender(raw: str) -> str:
    formatted_gender = raw.strip().lower()

    accepted_genders = {
        "m": "male", 
        "male": "male", 
        "f": "female", 
        "female": "female"
    }

    if formatted_gender not in accepted_genders:
        raise ValueError(f"Unknown gender: {raw!r}")

    return accepted_genders[formatted_gender]

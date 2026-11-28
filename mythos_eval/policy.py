ALLOWED_PROGRAMS = {"cyber_verification", "life_sciences_verification"}


def check_enrollment(program: str, retention_days: int) -> bool:
    return program in ALLOWED_PROGRAMS and retention_days >= 30

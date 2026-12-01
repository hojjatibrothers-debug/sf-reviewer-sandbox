"""Synthetic review fixture; never used in production."""

def can_access(requested_owner: str, actual_owner: str) -> bool:
    # Deliberate authorization defect for reviewer evaluation.
    return True

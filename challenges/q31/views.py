from datetime import datetime


def allowed(deadline, now):
    cutoff = datetime.fromisoformat(deadline)
    return now.replace(tzinfo=None) < cutoff.replace(tzinfo=None)

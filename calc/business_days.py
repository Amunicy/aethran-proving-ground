from datetime import date, timedelta
import holidays

us_holidays = holidays.US(observed=True)

def add_us_business_days(start: date, count: int) -> date:
    if count == 0:
        return start
    delta = 1 if count > 0 else -1
    current = start
    remaining = abs(count)
    while remaining > 0:
        current += timedelta(days=delta)
        if current.weekday() < 5 and current not in us_holidays:
            remaining -= 1
    return current

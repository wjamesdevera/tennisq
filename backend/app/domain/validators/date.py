from datetime import UTC, date, datetime, timedelta
from zoneinfo import ZoneInfo

manila_tz = ZoneInfo("Asia/Manila")


def is_not_past_date(d: date, tz: ZoneInfo = manila_tz, *, now_utc: datetime | None = None) -> bool:
    today_local = (now_utc or datetime.now(UTC)).astimezone(tz).date()
    return d >= today_local


def is_within_next_days(
    d: date, days_ahead: int, tz: ZoneInfo = manila_tz, *, now_utc: datetime | None = None
) -> bool:
    if days_ahead == 0:
        raise ValueError("Value should be a positive integer")

    today_local = (now_utc or datetime.now(UTC)).astimezone(tz).date()
    date_ahead = today_local + timedelta(days=days_ahead)
    return today_local <= d and d <= date_ahead

from datetime import date, datetime, timezone, timedelta
from zoneinfo import ZoneInfo

manila_tz = ZoneInfo("Asia/Manila")

def is_not_past_date(d: date, tz: ZoneInfo = manila_tz, *, now_utc: datetime | None = None) -> bool:
    today_local = (now_utc or datetime.now(timezone.utc)).astimezone(tz).date()
    return d >= today_local

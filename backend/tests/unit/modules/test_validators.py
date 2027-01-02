
from zoneinfo import ZoneInfo
from app.domain.validators.date import is_not_past_date

import time_machine
import datetime as dt


asia_singapore_tz = ZoneInfo("Asia/Manila")

class TestDate:
    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
    def test_is_not_past_date_with_date_today(self):
        local_today = dt.date.today()
        assert is_not_past_date(local_today) == True

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
    def test_is_not_past_date_with_date_yesterday(self):
        local_today = dt.date.today()
        local_yesterday = local_today - dt.timedelta(days=1)
        assert is_not_past_date(local_yesterday) == False

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=asia_singapore_tz))
    def test_is_not_past_date_with_date_tomorrow(self):
        local_today = dt.date.today()
        local_tomorrow = local_today + dt.timedelta(days=1)
        assert is_not_past_date(local_tomorrow) == True



from zoneinfo import ZoneInfo
from app.domain.validators.date import is_not_past_date, is_within_next_days


import time_machine
import datetime as dt
import pytest


manila_tz = ZoneInfo("Asia/Manila")

class TestDateIsNotPastDate:
    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_with_date_today(self):
        local_today = dt.date.today()
        assert is_not_past_date(local_today) == True

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_with_date_yesterday(self):
        local_today = dt.date.today()
        local_yesterday = local_today - dt.timedelta(days=1)
        assert is_not_past_date(local_yesterday) == False

    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_with_date_tomorrow(self):
        local_today = dt.date.today()
        local_tomorrow = local_today + dt.timedelta(days=1)
        assert is_not_past_date(local_tomorrow) == True




class TestDateIsNotWithinNextDays:
    local_today = dt.date(2027, 1, 1)


    @pytest.mark.parametrize(
        ("local_date", "expected"),
        [
            pytest.param(local_today, True,id="today"),
            pytest.param(local_today - dt.timedelta(days=1), False, id="yesterday"),
            pytest.param(local_today + dt.timedelta(days=1), True, id="tomorrow"),
            pytest.param(local_today + dt.timedelta(days=2), True, id="2-days-ahead"),
            pytest.param(local_today + dt.timedelta(days=3), True, id="3-days-ahead"),
            pytest.param(local_today + dt.timedelta(days=4), True, id="4-days-ahead"),
            pytest.param(local_today + dt.timedelta(days=5), True, id="5-days-ahead"),
            pytest.param(local_today + dt.timedelta(days=6), False, id="6-days-ahead"),
        ]
    )
    @time_machine.travel(dt.datetime(2027, 1, 1, 1, 24, tzinfo=manila_tz))
    def test_within_five_days(self, local_date, expected):
        assert is_within_next_days(local_date, 5) == expected
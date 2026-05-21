from datetime import datetime, timedelta, timezone

from hello_utils.datetime_utils import JST, format_date_jp, is_weekend, now_jst


class TestNowJst:
    def test_returns_jst(self) -> None:
        dt = now_jst()
        assert dt.tzinfo == JST

    def test_offset(self) -> None:
        dt = now_jst()
        assert dt.utcoffset() == timedelta(hours=9)


class TestFormatDateJp:
    def test_known_date(self) -> None:
        dt = datetime(2026, 1, 1, tzinfo=JST)
        assert format_date_jp(dt) == "2026年1月1日（木）"

    def test_default(self) -> None:
        result = format_date_jp()
        assert "年" in result and "月" in result and "日" in result


class TestIsWeekend:
    def test_saturday(self) -> None:
        sat = datetime(2026, 5, 23, tzinfo=JST)
        assert is_weekend(sat) is True

    def test_monday(self) -> None:
        mon = datetime(2026, 5, 25, tzinfo=JST)
        assert is_weekend(mon) is False

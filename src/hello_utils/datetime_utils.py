"""日時ユーティリティ関数"""

from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def now_jst() -> datetime:
    """日本時間（JST）の現在日時を返す"""
    return datetime.now(JST)


def format_date_jp(dt: datetime | None = None) -> str:
    """日付を日本語フォーマットで返す（例: 2026年5月21日（木））"""
    if dt is None:
        dt = now_jst()
    weekdays = ["月", "火", "水", "木", "金", "土", "日"]
    weekday = weekdays[dt.weekday()]
    return f"{dt.year}年{dt.month}月{dt.day}日（{weekday}）"


def days_until(target: str) -> int:
    """指定日付までの残り日数を返す（YYYY-MM-DD形式）"""
    target_date = datetime.strptime(target, "%Y-%m-%d").replace(tzinfo=JST)
    today = now_jst().replace(hour=0, minute=0, second=0, microsecond=0)
    delta = target_date - today
    return delta.days


def is_weekend(dt: datetime | None = None) -> bool:
    """週末（土日）かどうかを判定する"""
    if dt is None:
        dt = now_jst()
    return dt.weekday() >= 5

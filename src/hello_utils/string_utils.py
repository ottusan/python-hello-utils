"""文字列ユーティリティ関数"""

import re


def reverse_string(s: str) -> str:
    """文字列を逆順にする"""
    return s[::-1]


def count_vowels(s: str) -> int:
    """母音（a, e, i, o, u）の数を数える"""
    return sum(1 for c in s.lower() if c in "aeiou")


def to_snake_case(s: str) -> str:
    """キャメルケースをスネークケースに変換する"""
    result = re.sub(r"([A-Z])", r"_\1", s).lower().lstrip("_")
    return result


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """文字列を指定の長さに切り詰める"""
    if len(s) <= max_length:
        return s
    return s[: max_length - len(suffix)] + suffix


def is_palindrome(s: str) -> bool:
    """回文かどうかを判定する（大文字小文字・スペースを無視）"""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]

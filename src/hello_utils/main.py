"""メインエントリーポイント - Hello World とユーティリティのデモ"""

from hello_utils.string_utils import reverse_string, count_vowels, to_snake_case
from hello_utils.math_utils import factorial, is_prime, fibonacci
from hello_utils.datetime_utils import now_jst, format_date_jp, days_until

# Main
def main() -> None:
    print("=" * 50)
    print("  Hello!!, World! 🌍")
    print("  Python ユーティリティ デモ")
    print("=" * 50)

    # 文字列ユーティリティ
    print("\n📝 文字列ユーティリティ:")
    print(f"  reverse_string('Hello') → '{reverse_string('Hello')}'")
    print(f"  count_vowels('Hello World') → {count_vowels('Hello World')}")
    print(f"  to_snake_case('HelloWorld') → '{to_snake_case('HelloWorld')}'")

    # 数学ユーティリティ
    print("\n🔢 数学ユーティリティ:")
    print(f"  factorial(5) → {factorial(5)}")
    print(f"  is_prime(17) → {is_prime(17)}")
    print(f"  fibonacci(10) → {fibonacci(10)}")

    # 日時ユーティリティ
    print("\n🕐 日時ユーティリティ:")
    print(f"  now_jst() → {now_jst()}")
    print(f"  format_date_jp() → {format_date_jp()}")
    print(f"  days_until('2026-12-31') → {days_until('2026-12-31')}日")

    print("\n" + "=" * 50)
    print("  デモ完了！")
    print("=" * 50)


if __name__ == "__main__":
    main()

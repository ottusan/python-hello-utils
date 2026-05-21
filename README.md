# python-hello-utils

Python Hello World + 基本的なユーティリティ集

## セットアップ

```bash
pip install -e .
```

## 実行

```bash
hello-utils
# または
python -m hello_utils.main
```

## テスト

```bash
pip install pytest
pytest
```

## ユーティリティ一覧

### 文字列 (`hello_utils.string_utils`)
- `reverse_string(s)` - 文字列を逆順にする
- `count_vowels(s)` - 母音の数を数える
- `to_snake_case(s)` - キャメルケースをスネークケースに変換
- `truncate(s, max_length)` - 文字列を切り詰める
- `is_palindrome(s)` - 回文判定

### 数学 (`hello_utils.math_utils`)
- `factorial(n)` - 階乗
- `is_prime(n)` - 素数判定
- `fibonacci(n)` - フィボナッチ数列
- `gcd(a, b)` - 最大公約数
- `lcm(a, b)` - 最小公倍数

### 日時 (`hello_utils.datetime_utils`)
- `now_jst()` - 日本時間の現在日時
- `format_date_jp(dt)` - 日本語フォーマット
- `days_until(target)` - 指定日までの残り日数
- `is_weekend(dt)` - 週末判定

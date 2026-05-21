"""数学ユーティリティ関数"""


def factorial(n: int) -> int:
    """階乗を計算する（n!）"""
    if n < 0:
        raise ValueError("負の数の階乗は定義されていません")
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """素数かどうかを判定する"""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def fibonacci(n: int) -> list[int]:
    """フィボナッチ数列の最初の n 項を返す"""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


def gcd(a: int, b: int) -> int:
    """最大公約数を求める"""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """最小公倍数を求める"""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)

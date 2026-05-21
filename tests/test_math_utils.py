import pytest

from hello_utils.math_utils import factorial, fibonacci, gcd, is_prime, lcm


class TestFactorial:
    def test_zero(self) -> None:
        assert factorial(0) == 1

    def test_five(self) -> None:
        assert factorial(5) == 120

    def test_negative(self) -> None:
        with pytest.raises(ValueError):
            factorial(-1)


class TestIsPrime:
    def test_prime(self) -> None:
        assert is_prime(17) is True

    def test_not_prime(self) -> None:
        assert is_prime(4) is False

    def test_one(self) -> None:
        assert is_prime(1) is False

    def test_two(self) -> None:
        assert is_prime(2) is True


class TestFibonacci:
    def test_ten(self) -> None:
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_zero(self) -> None:
        assert fibonacci(0) == []

    def test_one(self) -> None:
        assert fibonacci(1) == [0]


class TestGcd:
    def test_basic(self) -> None:
        assert gcd(12, 8) == 4

    def test_coprime(self) -> None:
        assert gcd(7, 13) == 1


class TestLcm:
    def test_basic(self) -> None:
        assert lcm(4, 6) == 12

    def test_zero(self) -> None:
        assert lcm(0, 5) == 0

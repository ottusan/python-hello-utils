from hello_utils.string_utils import (
    count_vowels,
    is_palindrome,
    reverse_string,
    to_snake_case,
    truncate,
)


class TestReverseString:
    def test_basic(self) -> None:
        assert reverse_string("Hello") == "olleH"

    def test_empty(self) -> None:
        assert reverse_string("") == ""

    def test_single_char(self) -> None:
        assert reverse_string("a") == "a"


class TestCountVowels:
    def test_basic(self) -> None:
        assert count_vowels("Hello World") == 3

    def test_no_vowels(self) -> None:
        assert count_vowels("bcd") == 0

    def test_all_vowels(self) -> None:
        assert count_vowels("aeiou") == 5


class TestToSnakeCase:
    def test_camel_case(self) -> None:
        assert to_snake_case("HelloWorld") == "hello_world"

    def test_already_lower(self) -> None:
        assert to_snake_case("hello") == "hello"

    def test_multiple_words(self) -> None:
        assert to_snake_case("MyVariableName") == "my_variable_name"


class TestTruncate:
    def test_short_string(self) -> None:
        assert truncate("Hi", 10) == "Hi"

    def test_long_string(self) -> None:
        assert truncate("Hello, World!", 8) == "Hello..."

    def test_custom_suffix(self) -> None:
        assert truncate("Hello, World!", 8, "…") == "Hello, …"


class TestIsPalindrome:
    def test_palindrome(self) -> None:
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self) -> None:
        assert is_palindrome("hello") is False

    def test_with_spaces(self) -> None:
        assert is_palindrome("A man a plan a canal Panama") is True

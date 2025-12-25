from src.palindrome import is_palindrome, is_palindrome_number


def test_is_palindrome_examples():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("racecar")
    assert not is_palindrome("hello")


def test_is_palindrome_number_examples():
    assert is_palindrome_number(121)
    assert not is_palindrome_number(-121)
    assert not is_palindrome_number(10)

def is_palindrome(text: str) -> bool:
    clean_text = "".join(ch.lower() for ch in text if ch.isalnum())
    clean_text = clean_text.replace("ё", "е")
    return clean_text == clean_text[::-1]


assert is_palindrome("Лёша на полке клопа нашёл") == True
assert is_palindrome("топот") == True
assert is_palindrome("А роза упала на лапу Азора") == True
assert is_palindrome("12321") == True
assert is_palindrome("python") == False
assert is_palindrome("") == True
assert is_palindrome("О, духи, от уборки микробу-то и худо!") == True

print("Все тесты палиндрома пройдены успешно!")

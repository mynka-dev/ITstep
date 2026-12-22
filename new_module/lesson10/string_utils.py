def remove_punctuation(text: str):
    symbols = []
    for symbol in text:
        if symbol not in ",.?!;:":
            symbols.append(symbol)
    return "".join(symbols)


def count_vowels(text: str):
    vowels = "аеєиіїоуюяaeiouy"
    total = 0
    for ch in text:
        if ch.lower() in vowels:
            total += 1

    return f"голосних - {total}"


def is_palindrome(text: str):
    word = remove_punctuation(text)
    cleaned = [word]
    for ch in word:
        if ch != " ":
            cleaned.append(ch.lower())
    text_cleaned = "".join(cleaned)
    return text_cleaned == text_cleaned[::-1]


if __name__ == "__main__":
    function = input(
        "Введіть назву функції(remove_punctuation, count_vowels, is_palindrome): "
    ).strip()
    text = input("Введіть текст: ")

    if function == "remove_punctuation":
        print(remove_punctuation(text))
    elif function == "count_vowels":
        print(count_vowels(text))
    elif function == "is_palindrome":
        print("Чи є паліндромом:", is_palindrome(text))

from string_utils import remove_punctuation, count_vowels, is_palindrome


def analyze_text(text):
    cleaned_text = remove_punctuation(text)
    vowels_count = count_vowels(cleaned_text)
    palindrome_result = is_palindrome(text)

    print("Текст без пунктуації:", cleaned_text)
    print("Кількість голосних:", vowels_count)
    print("Чи є паліндромом:", palindrome_result)
    return cleaned_text


if __name__ == "__main__":
    user_text = input("Введіть текст: ")
    analyze_text(user_text)

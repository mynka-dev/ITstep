# Task1 Користувач вводить слова через пропуск а також число N.
# Відсортуйте ці слова в алфавітному порядку та виведіть перші N слів з відсортованого списку

# words = input("Введіть слова через пробіл: ").split()
# number = int(input("Введіть число: "))
#
# sorted_words = sorted(words, key=str.casefold)
#
#
# result = sorted_words[:number]
#
# for word in result:
#     print(word)


# Task2

# words = input("Введіть слова через пробіл: ").split()
#
# emails = []
# for word in words:
#     emails.append(f"{word}@gmail.com")
#
#
# for email in emails:
#     print(email)


# Task3


reviews = [
    "негативно",
    "скоріше негативно",
    "нейтрально",
    "скоріше позитивно",
    "позитивно",
]

counts = [0, 0, 0, 0, 0]


while True:
    answer = input("Варіант (або END): ").strip().lower()

    if answer == "end":
        break

    found = False
    for i in range(len(reviews)):
        if answer == reviews[i]:
            counts[i] += 1
            found = True
            break

    if not found:
        print("такої опції немає")

for i in range(len(reviews)):
    print(f"{counts[i]} - {reviews[i]}")

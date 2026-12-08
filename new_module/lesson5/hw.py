import random


# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибіп випадково слова зі списку
secret_word = random.choice(words)
attempts = 0

while True:
    guess = input("Вгадай слово з 5 літер: ").lower()

    if guess == "end":
        print(f"Гру завершено. Загадане слово було: {secret_word}")
        break

    if len(guess) != 5:
        print("Слово має складатися з 5 літер!")
        continue

    attempts += 1

    if guess == secret_word:
        print(f"Вітаю! Ти вгадав слово {secret_word}")
        break

    for i in range(5):
        if guess[i] == secret_word[i]:
            print(f"{guess[i]} — на своєму місці")

        elif guess[i] in secret_word:
            print(f"{guess[i]} — є у слові, але не на тому місці ")

        else:
            print(f"{guess[i]} — немає у слові")

    if attempts == 5:
        print(
            f"Гру завершено! Ви використали всі спроби\nЗагадане слово - {secret_word}"
        )
        break

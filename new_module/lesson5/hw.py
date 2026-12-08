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
    attempts += 1

    if guess == "end":
        print(f"Гру завершено. Загадане слово було: {secret_word}")
        break

    if len(guess) != 5:
        print("Слово має складатися з 5 літер!")
        attempts -= 1
        continue

    if guess == secret_word:
        print(f"Вітаю! Ти вгадав слово {secret_word}")

    guess_list = list(guess)
    secret_list = list(secret_word)

    for i in range(5):
        if guess_list[i] == secret_list[i]:
            print(f"{guess_list[i]} — на своєму місці")

        elif guess_list[i] in secret_word:
            print(f"{guess_list[i]} — є у слові, але не на тому місці ")

        else:
            print(f"{guess_list[i]} — немає у слові")

    if attempts == 5:
        print(
            f"Гру завершено! Ви використали всі спроби\nЗагадане слово - {secret_word}"
        )
        break

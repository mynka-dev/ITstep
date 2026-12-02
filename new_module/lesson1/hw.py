# Task1 Користувач вводить рядок англійською мовою.
# Порахуйте скільки в ньому голосних літер(aeuio)
# Виправіть помилки в коді

# text = input("Введіть рядок англійською мовою: ").strip().lower()
#
# count = 0
# for letter in text:
#     if "a" or "e" or "u" or "i" or "o " in letter:
#         count += 1
#
# print(f"Кількість голосних літер: {count}")


# Task2     Користувач вводить текст.
# Після чого запускається цикл і користувач вводить певне  слово.
# Треба це слово в тексті замінити на верхній регістр. Цикл закінчується коли введено EXIT


# text = "a big red fox is eating red apple "
# print(text)
# text_split = text.split()
# while True:
#     words = input("Введіть слово: ")
#     if words == "EXIT":
#         break
#     for word in range(len(text_split)):
#         if text_split[word] == words:
#             text_split[word] = text_split[word].upper()
#
#
# print( "Результат: ", " ".join(text_split))


# Task3  Користувач вводить текст.
# Порахуйте скільки в ньому речень


sentences = 0

while True:
    text = input("Введіть текст: ")
    text_split = text.replace(" ", "")
    if text == "EXIT":
        break
    for symbol in text_split:
        if symbol in ".!?":
            sentences += 1
print(f"В цьому тексті речень - {sentences}")

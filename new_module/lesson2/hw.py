# Task1

# text = input("Введіть слово та індекс: ")
# text_strip = text.strip()
# index = int(text_strip[-1])
# new_word = text_strip[:index] + "*" + text_strip[index + 1:]
# print(new_word)


# Task2

# word = input("Введіть слово: ").strip()
#
# result = word[0].upper() + word[1:-1] + word[-1].upper()
#
# print(result)


# Task3

#
# Користувач вводить слова, поки не введе END.
# Виведіть в кінці ті слова, які починаються і закінчуються на одну і ту саму літеру
# (регістр не важливий).
words = []


while True:
    text = input("Введіть слово(END для завершення): ").strip()
    if text == "END":
        break
    if text[0].lower() == text[-1].lower():
        words.append(text)
    else:
        continue
print(words)

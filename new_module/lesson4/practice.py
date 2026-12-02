# Task1


# colors = ["black", "yellow", "blue"]
#
# for color in colors:
#     print(color)
#
# print("\nКольори на літеру 'b':")
#
# for i in colors:
#     if i.startswith("b"):
#         print(i)
#
# print("\nКольори де більше 5-ти літер :")
# for i in colors:
#     if len(i) > 5:
#         print(i)
#
# print("\nНові кольори:")
# colors.append("red")
# colors.append("green")
# colors.append("purple")
# print(colors)
#
# print("\nУсі слова в списку upper :")
# for i in range(len(colors)):
#     colors[i] = colors[i].upper()
# print(colors)
#
# print("\nУсі слова, але без blue:")
# colors.remove("BLUE")
# print(colors)
#
# print("\nСписок в алфавітному порядку :")
# colors.sort()
# print(colors)
#
# print("\n елементи у форматі: 1. колір 2. колір :")
# for i in range(len(colors)):
#     print(f"{i + 1}. {colors[i]}")


# Task2

# words = input("Введіть слова через пропуск: ").split()
#
# for i in range(len(words)):
#     words[i] = f"**{words[i]}**"
# print(", ".join(words))


# Task3
# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product in products:
#   index = products.index(product)
#   price = prices[index]
#   print(f"Ціна товару {product}: {price} грн")
# else:
#   print("Такого товару немає в списку.")

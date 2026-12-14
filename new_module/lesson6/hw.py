# Task1  Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.” Bill Gates

#
# def show_text():
#     text = "“Don't compare yourself with anyone in this world…  \nif you do so, you are insulting yourself.” \nBill Gates "
#     return text
#
# text = show_text()
# print(text)


# Task2 Напишіть функцію, яка відображає пустий(лише межі) або заповнений квадрат. Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має бути заповненим


#
# def square(side_length  , symbol, is_full):
#     for row in range(side_length):
#         if is_full or row == 0 or row == side_length - 1:
#             print(side_length*symbol)
#         else:
#             if side_length == 1:
#                 print(symbol)
#             else:
#                 print(symbol + " " * (side_length - 2) + symbol)


# Task3
MENU = [
    ["Еспресо", 60],
    ["Американо", 75],
    ["Капучино", 90],
    ["Латте", 100],
]


def show_menu():
    print("\n--- Меню ---")
    for item in MENU:
        print(f"{item[0]} - {item[1]}")


def calculate_order(cups, coffee_name):
    coffee_name = coffee_name.strip().capitalize()
    for item in MENU:
        if coffee_name == item[0] and cups > 0:
            return item[1] * cups


while True:
    print("\n1. показати меню")
    print("2. замовити каву")
    print("3. вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        coffee_name = input("Яку каву бажаєте: ")
        cups = int(input(f"Введіть кількість чашок кави {coffee_name}: "))
        total = calculate_order(cups, coffee_name)

        if total > 0:
            print(f"\nВартість замовлення: {total} грн")
        else:
            print("Невірна назва кави або кількість чашок.")
    elif choice == "3":
        break
    else:
        print("Введітьт 1, 2 або 3")

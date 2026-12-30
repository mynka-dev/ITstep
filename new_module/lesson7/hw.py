# Task1
# Напишіть функцію, яка отримує ім’я студента та виводить повідомлення:
# «You are welcome, [студент]» За замовчуванням, має бути ваше ім’я

#
# def welcome_student(name :str = "Vlad") -> str:
#     return f"You are welcome,{name}"
#
# user_name = input("Введіть ваше ім'я або Enter для значення за замовчуванням: ").strip()
#
# if user_name:
#     message = welcome_student(user_name)
#
# else:
#     message = welcome_student()
# print(message)


# Task2   Напишіть функцію, яка отримує два числа як параметри та тип операції, що з ними можна зробити:
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
# За замовчуванням add

# def get_numbers(num1: float, num2: float, function: str = "add"):
#         if function == "add":
#             return num1 + num2
#         elif function == "diff":
#             return num1 - num2
#         elif function == "mult":
#             return  num1*num2
#         else:
#             print("Такої операції немає")
#             return
#
#
# num1 = float(input("Введіть перше число: "))
# num2 = float(input("Введіть друге число: "))
# function = input("Введіть дію: ").strip().lower()
#
#
# if function:
#     result = get_numbers(num1, num2, function)
#     print(result)
# else:
#     result = get_numbers(num1, num2)
#     print(result)

# Task3


def invitation(holiday, guests: list[str] = None) -> None:
    if not guests:
        print("No guest")
        return
    for guest in guests:
        print(f"{guest}, you are invited to {holiday}")


invitation("New Year", ["Vlad", "Oksana", "Mary"])
invitation("New Year", [])

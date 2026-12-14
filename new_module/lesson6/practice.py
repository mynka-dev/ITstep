# Task1 Напишіть функцію яка виводить на екран цитати(на трьох рядках з  лапками)
# “Don't let the noise of others' opinions  drown out your own inner voice.” Steve Job Використовуючи цю функцію виведіть цитати 3 рази


# def greeting():
#     print("“Don't let the noise of others' opinions  \ndrown out your own inner voice.” \n\t\t\t\t\t\tSteve Job ")
#
# greeting()
# greeting()
# greeting()


# Task2  Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення Логіка:
# ● якщо вартість замовлення більше 1000 грн – доставка безкоштовна
# ● якщо менше – доставка 80 грн Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return order_price, result


# delivery = calculate_delivery(1500)
# print(delivery)


# Task3   Напишіть функцію, яка просить користувача ввести додатнє число(вік, вартість тощо).
# Якщо користувач вводить від’ємне число, то продовжувати запитувати Параметри: текст підказки(можете використати його у функції input)
# Результат: число, додатнє число, яке ввів користувач Є код, який використовує цю функцію, використайте його для перевірки


def get_positive_number(prompt):
    value = float(input(prompt))
    while value <= 0:
        print("Число має бути додатнім.Спробуте ще раз")
        value = float(input(prompt))
    return value


# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)


# Task4  Використовуючи функції з завдання 2 та завдання 3, напишіть таку програму
# Користувач вводить вартість замовлення(якщо число від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати

order_price = get_positive_number("Введіть вартість замовлення: ")
price, delivery_price = calculate_delivery(order_price)
total_price = price + delivery_price

print(f"Ціна доставки: {delivery_price}")
print(f"Загальна ціна до сплати: {total_price}")

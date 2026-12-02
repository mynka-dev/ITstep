# Task 1  Ви з другом йдете до магазину за покупками.
# Кожен із вас має власний список товарів, які потрібно придбати.
# Деякі товари можуть повторюватися в обох списках.
# Посилання на списки товарів. На їх основі створіть нові списки:
# ● Усі товари з обох списків (об'єднайте списки).
# ● Усі товари з обох списків, але без повторень.
# ● Товари, які є в обох списках.
# ● Товари, які є у вашому списку, але відсутні у списку друга.


my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

all_items = my_list + friend_list
print(f"Усі товари з обох списків: {all_items}")

unique_items = []
for item in all_items:
    if item not in unique_items:
        unique_items.append(item)
print(f"Усі товари з обох списків, але без повторень: {unique_items}")


identical_items = []
for item in friend_list:
    if item in my_list:
        identical_items.append(item)
print(f"Товари, які є в обох списках: {identical_items}")


my_items = []
for item in my_list:
    if item not in friend_list:
        my_items.append(item)
print(f"Товари, які є у моєму списку, але відсутні у списку друга: {my_items}")

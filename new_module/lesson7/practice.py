# Task1


def show_list(items, heading):
    if not items:
        print("Список прожній")
        return
    print(heading)
    for item in items:
        print(f"\t{item}")


# приклад використання
products = ["Молоко", "Хліб", "Яйця", "Сир"]
show_list(products, "Вміст кошика")


# Task2


def find_names(names, letter):
    correct_names = []
    target = letter.lower()
    for name in names:
        if name[0].lower() == target:
            correct_names.append(name)

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
filtered_names = find_names(names, "а")

print(filtered_names)

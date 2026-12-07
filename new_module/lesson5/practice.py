# Task1
#
# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
#
#
# corrected_names = []
#
#
# for name in bad_names:
#     clean_names = " ".join(name.split()).title()
#     corrected_names.append(clean_names)
# print(corrected_names)


# Task2
#
# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
#
# hidden_passwords = []
#
#
# for card in bad_passwords:
#     cleaned  = card.replace(" ","").replace("-","")
#
#     if len(cleaned) == 16 and cleaned.isdigit():
#         hidden = cleaned[:4] + "*" * 8 + cleaned[-4:]
#         hidden_passwords.append(hidden)
# print(hidden_passwords)


# Task3
names = []
surnames = []
ages = []
specialities = []
grades_list = []

while True:
    choice = int(
        input(
            "1. додати нового студента "
            "\n2. переглянути всіх студентів "
            "\n3. знайти студента за прізвищем "
            "\n4. додати оцінку студенту "
            "\n5. показати середній бал студента "
            "\n6. видалити студента "
            "\n7. вихід "
            "\nВведіть номер: "
        )
    )

    if choice == 7:
        break

    if choice == 1:
        name = input("Введіть ім'я: ")
        surname = input("Введіть прізвище: ")
        age = input("Введіть вік: ")
        speciality = input("Введіть спецільність: ")
        grade = int(input("Введіть оцінку: "))

        names.append(name)
        surnames.append(surname)
        ages.append(age)
        specialities.append(speciality)
        grades_list.append(grade)
        grades_list.append([])

    elif choice == 2:
        for i in range(len(names)):
            print(
                f"{names[i]}, {surnames[i]},вік: {ages[i]}, спеціальність: {specialities[i]}, оцінки: {grades_list[i]}"
            )
        print()
    elif choice == 3:
        target = input("Введіть прізвище: ")
        for i in range(len(surnames)):
            if surnames[i] == target:
                print(
                    f"{names[i]}, {surnames[i]},вік: {ages[i]}, спеціальність: {specialities[i]}, оцінки: {grades_list[i]}"
                )
            else:
                print(f"Студента з прізвищем {target} не знайдено")
                continue
        print()
    elif choice == 4:
        target = input("Введіть прізвище: ")
        new_grade = input("Введіть нову оцінку: ")
        for i in range(len(surnames)):
            if surnames[i] == target:
                grades_list[i].append(new_grade)
            else:
                print(f"Студента з прізвищем {target} не знайдено")
                continue
        print()
    elif choice == 5:
        target = input("Введіть прізвище: ")
        for i in range(len(surnames)):
            if surnames[i] == target:
                avg = sum(grades_list[i] / len(grades_list))
                print(f"Середній бал студента {names[i]} {surnames[i]} = {avg}")
            else:
                print(f"Студента з прізвищем {target} не знайдено")
                continue
        print()
    elif choice == 6:
        target = input("Введіть прізвище: ")
        for i in range(len(surnames) - 1, -1, -1):
            if surnames[i] == target:
                names.pop(i)
                surnames.pop(i)
                ages.pop(i)
                specialities.pop(i)
                grades_list.pop(i)
            else:
                print(f"Студента з прізвищем {target} не знайдено")
                continue

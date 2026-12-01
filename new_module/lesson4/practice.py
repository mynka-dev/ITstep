# Task1


colors = ["black", "yellow", "blue"]

for i in colors:
    print(i)

print("\nКольори на літеру 'b':")

for i in colors:
    if i.startswith("b"):
        print(i)

print("\nКольори де більше 5-ти літер :")
for i in colors:
    if len(i) > 5:
        print(i)

print("\nНові кольори:")
colors.append("red")
colors.append("green")
colors.append("purple")
print(colors)

print("\nУсі слова в списку upper :")
for i in range(len(colors)):
    colors[i] = colors[i].upper()
print(colors)

print("\nУсі слова, але без blue:")
colors.remove("BLUE")
print(colors)

print("\nСписок в алфавітному порядку :")
colors.sort()
print(colors)

print("\n елементи у форматі: 1. колір 2. колір :")
for i in range(len(colors)):
    print(f"{i + 1}. {colors[i]}")

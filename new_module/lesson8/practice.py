# Task1


#
# def describe_product(name, price, currency="грн", available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
# #1
# print()
# describe_product("ноутбук", 25000)
#
# #2
# print()
# describe_product("ноутбук", 25000, "$", True)
#
# #3
# print()
# describe_product(price=25000, name="ноутбук", available=False, currency="$")
#
# #4
# print()
# describe_product("лампа", 21.50, "usd", False)
#
# #5
# print()
# describe_product("лампа", 21.50, "грн", False)
#
# #6
# print()
# describe_product(name="лампа", currency="$", price=21.50, available=True)


# Task2

# def coffee_ordering(name :str, size :str, sugar :int, milk_type: str = "без молока", togo: bool = False ) -> None:
#     print(f"{name.capitalize()}")
#     print(f"\n{size}")
#
#
#     if sugar == 0:
#         print("без цукру")
#     else:
#         print(f"{type}, {sugar} цукру")
#
#     if togo:
#         print("в закладі")
#     else:
#         print("з собою ")
#
#     print(f"Молоко: {milk_type}")
#
#
# coffee_ordering("Лате", "середній розмір ", 2, "вівсяне молоко", True)

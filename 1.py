print("Калькулятор")
print("Доступные группы операторов:")
print("1. Арифметические (+, -, *, /, //, %, **)")
print("2. Сравнения (==, !=, >, <, >=, <=)")
print("3. Логические (and, or, not)")
print("4. Побитовые (&, |, ^, ~, <<, >>)")
print("5. Принадлежность (in, not in)")
print("6. Тождественность (is, is not)")

choice = input("\nВыберите группу операторов (1-6): ")

# Арифметические операторы
if choice == "1":
    a = float(input("Введите первое число: "))
    operator = input("Введите оператор (+, -, *, /, //, %, **): ")
    b = float(input("Введите второе число: "))

    if operator == "+":
        print("Результат:", a + b)
    elif operator == "-":
        print("Результат:", a - b)
    elif operator == "*":
        print("Результат:", a * b)
    elif operator == "/":
        if b != 0:
            print("Результат:", a / b)
        else:
            print("Ошибка: делить на 0 нельзя!")
    elif operator == "//":
        if b != 0:
            print("Результат:", a // b)
        else:
            print("Ошибка: делить на 0 нельзя!")
    elif operator == "%":
        if b != 0:
            print("Результат:", a % b)
        else:
            print("Ошибка: делить на 0 нельзя!")
    elif operator == "**":
        print("Результат:", a ** b)
    else:
        print("Неизвестный оператор")

# Операторы сравнения
elif choice == "2":
    a = float(input("Введите первое число: "))
    operator = input("Введите оператор (==, !=, >, <, >=, <=): ")
    b = float(input("Введите второе число: "))

    if operator == "==":
        print(a == b)
    elif operator == "!=":
        print(a != b)
    elif operator == ">":
        print(a > b)
    elif operator == "<":
        print(a < b)
    elif operator == ">=":
        print(a >= b)
    elif operator == "<=":
        print(a <= b)
    else:
        print("Неизвестный оператор")

# Логические операторы
elif choice == "3":
    a = bool(int(input("Введите первое значение (0 или 1): ")))
    operator = input("Введите оператор (and, or, not): ")

    if operator == "not":
        print(not a)
    else:
        b = bool(int(input("Введите второе значение (0 или 1): ")))
        if operator == "and":
            print(a and b)
        elif operator == "or":
            print(a or b)
        else:
            print("Неизвестный оператор")

# Побитовые операторы
elif choice == "4":
    a = int(input("Введите первое число: "))
    operator = input("Введите оператор (&, |, ^, ~, <<, >>): ")

    if operator == "~":
        print(~a)
    else:
        b = int(input("Введите второе число: "))
        if operator == "&":
            print(a & b)
        elif operator == "|":
            print(a | b)
        elif operator == "^":
            print(a ^ b)
        elif operator == "<<":
            print(a << b)
        elif operator == ">>":
            print(a >> b)
        else:
            print("Неизвестный оператор")

# Принадлежность
elif choice == "5":
    element = input("Введите элемент: ")
    collection = input("Введите строку или список (через пробел): ").split()
    operator = input("Введите оператор (in, not in): ")

    if operator == "in":
        print(element in collection)
    elif operator == "not in":
        print(element not in collection)
    else:
        print("Неизвестный оператор")

# Тождественность
elif choice == "6":
    a = input("Введите первое значение: ")
    b = input("Введите второе значение: ")
    operator = input("Введите оператор (is, is not): ")

    if operator == "is":
        print(a is b)
    elif operator == "is not":
        print(a is not b)
    else:
        print("Неизвестный оператор")

else:
    print("Неверный выбор группы операторов")
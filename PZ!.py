# 1 zad
print("Привет!")

# 2 zad
name = input("Введите имя пользователя: ")
print("Дарова, " + name)

# 3 zad
first_number = int(input("Введите первое число: "))
second_number = int(input("Введите второе число: "))
b = first_number + second_number
print(b)

# 4 zad
first_number1 = float(input("Введите первое число: "))
second_number2 = float(input("Введите второе число: "))

if second_number2 == 0:
    b = first_number1 + second_number2
    k = first_number1 - second_number2
    z = first_number1 * second_number2
    m = "Операции деления на ноль невозможны"
    t = "Операции деления на ноль невозможны"
    d = "Операции деления на ноль невозможны"
    g = first_number1 ** second_number2
    print(b, k, z, m, t, d, g, sep="\n")
else:
    b = first_number1 + second_number2
    k = first_number1 - second_number2
    z = first_number1 * second_number2
    m = first_number1 / second_number2
    t = first_number1 // second_number2
    d = first_number1 % second_number2
    g = first_number1 ** second_number2
    print(b, k, z, m, t, d, g, sep="\n")

# 5 zad
num1 = int(input("Введите число: "))
if num1 % 2 == 0:
    print("Число четное")
else:
    print("Число нечетное")

# 6 zad
num2 = int(input("Введите число: "))
if num2 > 0:
    print("Число положительное")
elif num2 < 0:
    print("Число отрицательное")
else:
    print("Число равно 0")

# 7 zad
num3 = int(input("Введите число: "))
for i in range(1, 11):
    print(num3, 'x', i, '=', num3 * i)

# 8 zad (bez biblioteki factorial)
num4 = int(input("Введите число для вычисления факториала: "))

if num4 < 0:
    print("Нельзя")
else:
    num5 = 1
    for i in range(1, num4 + 1):
        num5 *= i
    print(num5)

# 9 zad
num6 = int(input("Введите число: "))
if num6 <= 1:
    print("Число непростое")
else:
    is_prime = True
    for i in range(2, num6):
        if num6 % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Число простое")
    else:
        print("Число непростое")

# 10 zad
num8 = int(input("Введите первое число: "))
num9 = int(input("Введите второе число: "))
num10 = int(input("Введите третье число: "))
l = min(num8, num9, num10)
v = max(num8, num9, num10)
print("Минимальное значение:", l)
print("Максимальное значение:", v)


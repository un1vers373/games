import math

def hz():
    print("Здарова! Я твой калькулятор.")
    
    while True:
        print("\nВыбери операцию:")
        print("1. Сложение (+)")
        print("2. Вычитание (-)")
        print("3. Умножение (*)")
        print("4. Деление (/)")
        print("5. Возведение в степень (^)")
        print("6. Квадратный корень (√)")
        print("7. Выход")

        salfetka = input("Введи номер операции: ")

        if salfetka == "7":
            print("Пака!")
            break

        if salfetka in ["1","2","3","4","5"]:
            salfetka1 = float(input("Введи первое число: "))
            salfetka2 = float(input("Введи второе число: "))

            if salfetka == "1":
                print(f"Результат: {salfetka1 + salfetka2}")
            elif salfetka == "2":
                print(f"Результат: {salfetka1 - salfetka2}")
            elif salfetka == "3":
                print(f"Результат: {salfetka1 * salfetka2}")
            elif salfetka == "4":
                if salfetka2 != 0:
                    print(f"Результат: {salfetka1 / salfetka2}")
                else:
                    print("Ошибка, Делить на ноль нельзя!")
            elif salfetka == "5":
                print(f"Результат: {salfetka1 ** salfetka2}")

        elif salfetka == "6":
            n = float(input("Введи число: "))
            if n >= 0:
                print(f"Результат: {math.sqrt(n)}")
            else:
                print("Нельзя взять корекнь из отрицательного числа.")
        else:
            print("Неверный выборб Попробуй снова.")

hz()

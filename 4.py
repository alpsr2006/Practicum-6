a = input("Введите координаты клетки: ")
if len(a) != 2:
    print("Ошибка: введите две координаты (буква и цифра)")
else:
    letter = a[0]
    number = a[1]
    if not ('a' <= letter <= 'h'):
        print("Ошибка: буква должна быть от a до h")
    elif not ('1' <= number <= '8'):
        print("Ошибка: цифра должна быть от 1 до 8")
    else:
        # Преобразуем букву в число
        letter_number = ord(letter) - ord('a') + 1
        # если сумма четная - светлый, если нечетная - темный
        if (letter_number + int(number)) % 2 == 0:
            print("чёрный")
        else:
            print("белый")

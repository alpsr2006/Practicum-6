digits = [0]
for num in range(1, 201):
    num_digits = []
    t = num
    while t > 0:
        num_digits.append(t % 10)
        t //= 10
    # Разбиваем число на отдельные цифры
    # Добавляем цифры в правильном порядке (от старшего разряда к младшему)
    for i in range(len(num_digits)-1, -1, -1):
        digits.append(num_digits[i])
n = int(input('Введите цифру: '))
print(digits[n-1])
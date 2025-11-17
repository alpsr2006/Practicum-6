r = 6.5
max_d = r * 2
A,B = map(float, input("Введите длину покрытия AxB (в метрах): ").split('x'))
d = (A ** 2 + B ** 2) ** 0.5
if d <= max_d:
    print("да")
else:
    print("нет")

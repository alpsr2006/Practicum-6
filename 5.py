a = input()
# Преобразуем буквы в числа: a->1, b->2, ..., h->8
x1 = ord(a[0]) - ord('a') + 1
y1 = int(a[1])
x2 = ord(a[3]) - ord('a') + 1
y2 = int(a[4])
if (abs(x1 - x2) == 2 and abs(y1 - y2) == 1) or (abs(x1 - x2) == 1 and abs(y1 - y2) == 2):
    print("верно")
else:
    print("ошибка")

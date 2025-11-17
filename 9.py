import math, turtle as t
xc1, yc1 = map(int, input('Введите координаты центра 1 окружности: ').split(','))
r1 = int(input('Введите радиус 1 окружности: '))
xc2, yc2 = map(int, input('Введите координаты центра 2 окружности: ').split(','))
r2 = int(input('Введите радиус 2 окружности: '))
d = math.sqrt((xc1 - xc2)**2 + (yc1 - yc2)**2)
if d > r1 + r2:
    print("Окружности лежат одна вне другой, не касаясь")
elif d == r1 + r2:
    print("Окружности имеют внешнее касание")
elif d < r1 + r2 and d > abs(r1 - r2):
    print("Окружности пересекаются")
elif d == abs(r1 - r2) and d != 0:
    print("Окружности имеют внутреннее касание")
elif d == 0 and r1 == r2:
    print('Окружности совпадают')
else:
    print("Одна окружность лежит внутри другой, не касаясь")
t.speed(5)
t.penup()
t.goto(xc1,yc1 - r1)
t.pendown()
t.circle(r1)
t.penup()
t.goto(xc2,yc2 - r2)
t.pendown()
t.circle(r2)
t.hideturtle()
t.done()

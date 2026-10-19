from math import *
# -----задание 1------
print("введите угол а в градусах")
while True:
    try:
        a=float(input())
        if 0 < a <90:
            break
        print("угол должен быть от 0 и до 90. повторите ваод:")
    except:
        print("ошибка, нужно число, повторите ввод:")
print("введтте скорость v0 в км/ч:")
while True:
    try:
        v =float(input())
        if v> 0:
            break
        print("ошибка, скорость должна быть больше 0, повторите ввод:")
    except:
        print("ошика, нужно число, повторите ввод:")

a = radians(a)
v=v/3.6
g=9.81
x=0
y=0
while y >=0:
    x+=0.01
    y = x * tan(a) - g*x**2/(2*v**2*cos(a)**2)
print("снаряд уйдет под звемлю при х=", round(x, 2))

# ---------2 задание--------
print("введите длины А и В:")
while True:
    try:
        A = float(input())
        B = float(input())
        if A > B >0:
            break
        print("надо А>В>0, повторите ввод:")
    except:
        print("ошибка, нужно число, повторите ввод:")
while A>=B:
    A -=B
print("незанятая частьЖ", round(A, 4))

#-----3 задание-------
print("Введите X0, X1, dX:")
while True:
    try:
        x0 = float(input())
        x1 = float(input())
        dx = float(input())
        if x0<x1 and dx>0:
            break
        print("надо Х0<X1 и dX > 0, повторите ввод:")
    except:
        print("ошибка, нужно число, повторите ввод:")
for i in range(int((x1-x0)/dx + 0.000001)+ 1):
    x= x0 + i * dx
    if x<0:
        z=x**2
    elif 0<x<=1:
        z=sin(x)
    else:
        z=cos(x)
    print(round(x, 3), round(z, 4))
#Kisel Artyom
import math
x=int(input("Введите значение x:"))
#если число меньше 0, то возводит его в квадрат, а если больше, то возводит его под корень
if x<0:
    f=pow(x,2)
else:
    f=math.sqrt(x)
print(f)
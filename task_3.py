#Kisel Artyom
day=int(input("введите день:"))
month=int(input("введите месяц:"))
#проверка
if (month==12 and day<=31) or (month==1 and day<=31) or (month==2 and day<=28):
    print("зима")
elif (month==3 and day<=31) or (month==4 and day<=30) or (month==5 and day<=31):
    print("весна")
elif (month==6 and day<=30) or (month==7 and day<=31) or (month==8 and day<=31):
    print("лето")
elif (month==9 and day<=30) or (month==10 and day<=31) or (month==11 and day<=30):
    print("осень")
else:
    print("введены неправильные значения")

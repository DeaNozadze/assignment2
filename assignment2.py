#task1

a = int(input('insert length of a'))
b = int(input('insert length of b'))
c = (a**2 + b**2)**(1/2)
print(f"length of c is {c} and area will be {a*b/2}")

#task2
time = int(input("insert time in seconds  "))

hours = time//3600
minutes = (time - hours * 3600)//60
seconds = time - hours * 3600 - minutes * 60
print(f"hours:{hours}, minutes:{minutes}, seconds:{seconds}")
while True:
    try:
        bodyweight = float(input('თქვენი მასა კილოგრამებში: '))
        break
    except ValueError:
        print('მასა უნდა იყოს რიცხვი')

valid_height = False

while not valid_height:
    try:
        height = float(input('თქვენი სიმაღლე მეტრებში: '))
        BMI = bodyweight / height**2
        valid_height = True
    except ValueError:
        print('სიმაღლე უნდა იყოს რიცხვი')
    except ZeroDivisionError:
        print('0-ზე გაყოფა ვერ მოხდება!')

if BMI < 18.5:
    print('თქვენ ხართ ქვედა ზღვარში')
elif 18.5 <= BMI < 25:
    print('თქვენ ხართ ნორმალურ რეინჯში')
else:
    print('თქვენ ხართ ზედა ზღვარში')




#2
while True:
    while True:
        try:
            a = float(input("შეიყვანეთ პირველი რიცხვი: "))
            break
        except ValueError:
            print(" უნდა იყოს რიცხვი")

    while True:
        try:
            b = float(input("შეიყვანეთ მეორე რიცხვი:: "))
            break
        except ValueError:
            print("უნდა იყოს რიცხვი")

    while True:
        try:
            operator = input("აირჩიე: x, :, +, or -: ").strip()

            if operator not in ["x", ":", "+", "-"]:
                raise ValueError("აირჩიეთ ოპერატორი ჩამოთლილთაგან")

            else:
                break
        except ValueError as v:
            print(v)

    if operator == "x":
        print(a * b)
        break
    elif operator == "-":
        print(a - b)
        break
    elif operator == ":":
        try:
            print(a / b)
            break
        except ZeroDivisionError:
            print("0-ზე გაყოფა შეუძლებელია")
    elif operator == "+":
        print(a + b)
        break



#3 task
class MyError(Exception):
    pass


while True:
    while True:
        try:
            a = int(input("პირველი რიცხვი: "))
            break
        except ValueError:
            print("შეიყვანეთ რიცხვი!")

    while True:
        try:
            b = int(input("მეორე რიცხვი: "))
            break
        except ValueError:
            print("შეიყვანეთ რიცხვი!")

    while True:
        try:
            c = int(input("მესამე რიცხვი "))
            break
        except ValueError:
            print("შეიყვანეთ რიცხვი!")

    try:
        if a == b or b == c or c == a:
            raise MyError("არც ერთი წყვილი არ უნდა იყოს ტოლი.")

        if a - b > 0:
            n = a
        else:
            n = b

        if n - c > 0:
            m = n
        else:
            m = c

        print(f"უდიდესია: {m}")
        break

    except MyError as k:
        print(k)
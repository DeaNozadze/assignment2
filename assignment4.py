#1

while True:
    try:
        mass = float(input('Insert mass in kgs: '))
        break
    except ValueError:
        print('Please insert a valid number')

valid_height = False

while not valid_height:
    try:
        height = float(input('Insert height in meters: '))
        BMI = mass / height**2
        valid_height = True
    except ValueError:
        print('Please insert a valid number')
    except ZeroDivisionError:
        print('Cannot divide by zero!')

if BMI < 18.5:
    print('You are underweight')
elif 18.5 <= BMI < 25:
    print('You are in normal weight')
else:
    print('You are overweight')




#2
while True:
    while True:
        try:
            a = float(input("insert first number: "))
            break
        except ValueError:
            print(" not a valid number.")

    while True:
        try:
            b = float(input("Insert second number: "))
            break
        except ValueError:
            print("please insert a valid number.")

    while True:
        try:
            operator = input("Choose x, :, +, or -: ").strip()

            if operator not in ["x", ":", "+", "-"]:
                raise ValueError("invalid operator.")

            else:
                break
        except ValueError as e:
            print(e)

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
            print("Cannot divide by zero!")
    elif operator == "+":
        print(a + b)
        break



#3 task
class MyError(Exception):
    pass


while True:
    while True:
        try:
            a = int(input("num1: "))
            break
        except ValueError:
            print("Insert an integer!")

    while True:
        try:
            b = int(input("num2: "))
            break
        except ValueError:
            print("Insert an integer!")

    while True:
        try:
            c = int(input("num3: "))
            break
        except ValueError:
            print("Insert an integer!")

    try:
        if a == b or b == c or c == a:
            raise MyError("The three numbers must be different.")

        if a - b > 0:
            n = a
        else:
            n = b

        if n - c > 0:
            m = n
        else:
            m = c

        print(f"Largest number: {m}")
        break

    except MyError as e:
        print(e)
# دریافت ورودی‌های اعداد از کاربر
number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

# دریافت نماد از کاربر
operator = input("Enter the operator: (+, -, *, /,%): ")

# بررسی عملگر و انجام عملیات مربوطه
if operator == '+':
    # عملیات جمع
    result = number1 + number2
    print(f"{number1} + {number2} = {result}")

elif operator == '-':
    # عملیات تفریق
    result = number1 - number2
    print(f" {number1} - {number2} = {result}")

elif operator == '*':
    # عملیات ضرب
    result = number1 * number2
    print(f"{number1} * {number2} = {result}")

elif operator == '/':
    #عملیات تقسیم   
    result = number1 / number2
    print(f"{number1} / {number2} = {result}")

elif operator == '%':
    #عملیات تقسیم باقیمانده
    result = number1 % number2
    print(f"{number1} % {number2} = the remainder: {result}")
else:
    print("error Your command is incorrect.")
import winsound
winsound.Beep(1500,100)
winsound.Beep(1000,100)
winsound.Beep(900,100)
winsound.Beep(800,100)
winsound.Beep(700,100)
winsound.Beep(800,100)
winsound.Beep(900,100)
winsound.Beep(1000,100)
winsound.Beep(1500,100)
#پایان
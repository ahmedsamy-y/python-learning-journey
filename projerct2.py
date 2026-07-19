print('I will help you calculate what you want.')
num1=float(input("Enter your number: "))
num2=float(input("Enter your second number: "))
operation=input("Enter the calculation you want: ")

if operation== "+":
    print(num1 + num2)
elif operation== "-":
    print(num1 - num2)
elif operation== "*":
    print(num1 * num2)
elif operation== "/":
    if num2==0:
        print("Error: Cannot divide by zero")
    else:
        print(num1 / num2)
else:
    print("Invalid operation")

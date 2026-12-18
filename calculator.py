num1 = float(input("Enter the first number: "))
operator = input("Choose an operator(+ or - or * or /): ")
num2 = float(input("Enter the second number: "))
if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 != 0: 
        print(num1 / num2)
    else: 
        print("Cannot divide by zero!")
else:
    print("Invalid operator!")

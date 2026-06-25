while True:

    num1  = float(input("Enter a number: "))
    num2  = float(input("Enter a second number: "))
    operator  = input("Enter an operator: ")

    if operator == '+':
       print(num1 + num2)
    elif operator == '-':
       print(num1 - num2)
    elif operator == '*':
        print(num1 * num2)
    elif operator == '/':
        print(num1 / num2)
    elif operator == '%':
        print(num1 % num2)
    elif operator == '**':
        print(num1 ** num2)
    elif operator == '//':
        print(num1 // num2)
    elif operator == 'sqrt':
        print(num1 ** 0.5)
    elif operator == 'clear':
        num1 = 0
        num2 = 0
    else:
        print("Invalid Operator")
    
    again = input("Again? (yes/no): ")
    
    if again != "yes":
        break  #exit the loop


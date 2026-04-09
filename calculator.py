while True:
    num1 = float(input("Enter a first number!"))
    num2 = float(input("Enter a second number!"))
    op = input("Enter a operator!")
    if op == "+":
        sum = num1 + num2
        print(sum)
    elif op == "-":
        sub = num1-num2
        print(sub)
    elif op == "*":
        mul = num1 * num2
        print(mul)
    elif op == "/":
        if num2 == 0:
            print("You can't divide the number by 0!")
        else:
            div = num1/num2
            print(div)
    elif op == "%":
        mod = num1 % num2
        print(mod)
    else: 
        print("We don't have that operator so far! Sorry!")
    
    choice = input("Do you want to continue? (y/n) ")
    if choice.lower() != "y":
        break




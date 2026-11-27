import math

print("**** WELCOME TO THE CALCULATOR ****")
print("-- PRESS Q TO TERMINATE --")

while True:

    first = input("Enter first number (q to exit): ")

    if first.strip().lower() == "q":
        print("\nGoodbye!\n")
        break

    try:
        a = float(first)
        b = float(input("Enter second number: "))
        # float() also accepts "nan" and "inf", which are not usable numbers
        if not (math.isfinite(a) and math.isfinite(b)):
            raise ValueError
    except ValueError:
        print("Error : please enter a valid number.")
        continue
    operator= input("Enter an operator(+ ,- ,* ,/ ): ").strip()

    while operator not in ("+", "-", "*", "/"):
        print("This is not a valid operator.")
        operator= input("Enter an operator(+ ,- ,* ,/ ): ").strip()

    # .15g hides rounding noise such as 0.1 + 0.2 = 0.30000000000000004 and shows 8.0 as 8;
    # adding 0.0 turns the -0.0 of 0 * -5 into 0.0
    if operator == "+":
        ans = a + b
        print(f"The answer is : {ans:.15g}")
        
    elif operator == "-":
        ans = a - b
        print(f"The answer is : {ans:.15g}")

    elif operator == "*":
        ans = a * b + 0.0
        print(f"The answer is : {ans:.15g}")

    elif operator == "/":

        if b == 0:
            print("Error : cannot divide by zero.")
            continue 

        ans = a / b + 0.0
        print(f"The answer is : {ans:.15g}")
         

    


    

             




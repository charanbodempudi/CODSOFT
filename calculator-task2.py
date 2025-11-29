print("----- Simple Calculator -----")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Modulus (%)")
print("5. Division (%)")


choice = input("Enter your choice (1/2/3/4/5): ")

if choice == '1':
    result = num1 + num2
    print(f"Result: {num1} + {num2} = {result}")

elif choice == '2':
    result = num1 - num2
    print(f"Result: {num1} - {num2} = {result}")

elif choice == '3':
    result = num1 * num2
    print(f"Result: {num1} * {num2} = {result}")

elif choice == '4':
    if num2 != 0:
        result = num1 % num2
        print(f"Result: {num1} % {num2} = {result}")
    else:
        print("Error: Cannot perform modulus with zero!")

elif choice == '5':
    if num2 != 0:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero!")

else:
    print("Invalid choice! Please choose 1, 2, 3, or 4.")

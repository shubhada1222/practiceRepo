print("Simple Calculator - Add & Subtract Two Numbers")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    sum_result = num1 + num2
    diff_result = num1 - num2

    print("\nResults:")
    print("Sum:", sum_result)
    print("Difference:", diff_result)

except ValueError:
    print("Error: Please enter valid numeric values.")
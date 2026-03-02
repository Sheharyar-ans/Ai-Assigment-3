num1 = float(input("Pehla number enter karein: "))
operator = input("Operator enter karein (+, -, *, /, **): ")
num2 = float(input("Doosra number enter karein: "))

if operator == '+':
    print(f"Result: {num1 + num2}")
elif operator == '-':
    print(f"Result: {num1 - num2}")
elif operator == '*':
    print(f"Result: {num1 * num2}")
elif operator == '/':
    print(f"Result: {num1 / num2}")
elif operator == '**':
    print(f"Result: {num1 ** num2}")
else:
    print("Ghalat operator!")
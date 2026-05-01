def factorial(n):
    result = 1
    if n < 0:
        print("No factorial of negative numbers")
    elif n == 0 or n == 1:
        return 1
    for i in range(2, n + 1):
        result = result * i
    return result


n = int(input("Enter a Number: "))
print(factorial(n))

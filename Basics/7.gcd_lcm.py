def gcd(a, b):
    if a == 0:
        return b
    if b == 0:
        return a
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a * b) // gcd(a, b)


a = int(input("Enter first Number: "))
b = int(input("Enter second Number: "))
print("HCG or GCD is: ", gcd(a, b))
print("Lcm is: ", lcm(a, b))

def leap_year(n):
    if n % 400 == 0:
        return True
    if n % 100 == 0:
        return False
    if n % 4 == 0:
        return True
    return False


n = int(input("Enter a year: "))
print(leap_year(n))

def prime_no(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_no_in_range(start, end):
    for num in range(start, end + 1):
        if prime_no(num):
            print(num)


start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
prime_no_in_range(start, end)

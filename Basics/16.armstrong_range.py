def armstrong_no(n):
    sum = 0
    temp = n
    nod = len(str(n))
    while temp > 0:
        digit = temp % 10
        sum += digit**nod
        temp //= 10
    return sum == n


def armstrong_in_range(start, end):
    for num in range(start, end + 1):
        if armstrong_no(num):
            print(num)


start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
armstrong_in_range(start, end)

def armstrong_no(n):
    sum = 0
    temp = n
    nod = len(str(n))
    while temp > 0:
        digit = temp % 10
        sum += digit**nod
        temp //= 10
    return sum == n


n = int(input("Enter a number: "))
print(armstrong_no(n))

def reverse_num(n):
    count = 0
    num = n
    rev_num = 0
    while n > 0:
        last_digit = n % 10
        rev_num = rev_num * 10 + last_digit
        n = n // 10
    return rev_num


n = int(input("Enter a number: "))
print("Reverse of the number is:", reverse_num(n))

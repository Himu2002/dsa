def palindrome_num(n):
    num = n
    rev_num = 0
    while n > 0:
        last_digit = n % 10
        rev_num = rev_num * 10 + last_digit
        n = n // 10
    return rev_num == num


n = int(input("Enter a number: "))
print(palindrome_num(n))

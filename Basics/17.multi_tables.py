def print_table(n):
    if n <= 0:
        print("Enter a positive number.")
        return
    for i in range(1, 11):
        print(n, "* ", i, "= ", n * i)


n = int(input("Enter a number: "))
print_table(n)

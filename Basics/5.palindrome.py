def palindrome(s):
    return s == s[::-1]


s = input("Enter a String or Nnumber: ")
print(palindrome(s))

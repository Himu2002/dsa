def vc_count(s):
    vowels = set("aeiouAEIOU")
    vowel_count = 0
    consonant_count = 0

    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


s = input("Enter a string: ")
v, c = vc_count(s)
print("Vowels:", v)
print("Consonants:", c)

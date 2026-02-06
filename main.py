import string 

alphabets = list(string.ascii_uppercase + string.ascii_lowercase)


def shift_letter(c, n):
    if c not in alphabets:
        return c
    i = alphabets.index(c)
    return alphabets[(i + n ) % len(alphabets)]

def shift_word(word, n):
    return '' .join(shift_letter(c, -n) for c in word)


def unshift_word(word, n):
    return '' .join(shift_letter(c, -n) for c in word)


print(shift_word("TRYHACKME", 3)) # WUBKDFNPH
print(unshift_word("WUbKDFNPH", 3))
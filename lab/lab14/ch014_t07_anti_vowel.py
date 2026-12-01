def anti_vowel(text):
    vowels = "aeiouAEIOU"
    result = ""
    for letter in text:
        if letter not in vowels:
            result += letter
    return result

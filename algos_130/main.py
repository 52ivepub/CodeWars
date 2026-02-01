
url = 'https://www.codewars.com/kata/5b39e3772ae7545f650000fc/train/python'

s = "my cat is my cat fat"
# ), "my cat is fat"
# ), "alpha beta gamma delta"

def remove_duplicate_words(s):
    result = ''
    for word in s.split():
        if word in result: continue
        result += f"{word} "
    return result.strip()


print(remove_duplicate_words(s))


def spin_words(sentence):
    word_list = [i if len(i) < 5 else i[::-1] for i in sentence.split()]
    return " ".join(word_list)


# print(spin_words("Hey fellow warriors"))

# "Hey fellow warriors"), "Hey wollef sroirraw"

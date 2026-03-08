
url = ''

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ ?!@#&()|<>.:=-+*/0123456789"

def flap_display(lines, rotors):
    result = ""
    for num in rotors[0]:
        variable = ""
        for char in lines[0]:
            place = ALPHABET.index(char) + num
            while place >= 54:
                place = place-54
            variable += ALPHABET[place]
        result += variable[0]
        lines[0] = variable[1:]
    return [result]

print(flap_display(lines=["CODE"], rotors=[[20,20,28,0]]))


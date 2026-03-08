
url = ''

s = "abcd\nefgh\nijkl\nmnop"

def rot(strng):
    return strng[::-1]

def selfie_and_rot(strng):
    str_1 = f"{'.'*len(s.split())}\n".join(s.split(sep="\n"))
    str_2 =  f"{'.'*len(s.split())}\n".join(rot(strng).split(sep="\n"))
    return str_1 + f"{'.'*len(s.split())}\n" + f"{'.'*len(s.split())}" + str_2


def oper(fct, s):
    pass

# print(rot(strng=s))
print(selfie_and_rot(strng=s))


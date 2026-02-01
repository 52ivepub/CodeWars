
url = ''

str_ = "Hello"
# ), ["elloH", "lloHe", "loHel", "oHell", "Hello"])

def rotate(str_):
    product = []
    for i in range(len(str_)):
        str_ = str_[1:] + str_[0]
        product.append(str_)
    return product

print(rotate(str_))

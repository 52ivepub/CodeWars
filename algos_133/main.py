
url = 'https://www.codewars.com/kata/5a4138acf28b82aa43000117/train/python'
array = [5, 1, 2, 3, 1, 4]
# ), 6
def adjacent_element_product(array):
    product = [array[i]*array[i+1] for i in range(len(array)-1)]
    return max(product)
    # for i in range(len(array)-1):
    #     product.append(array[i]*array[i+1])



print(adjacent_element_product(array))

url = 'https://www.codewars.com/kata/5a431c0de1ce0ec33a00000c/train/python'

arr, n = [6, -25, 3, 7, 5, 5, 7, -3, 23], 1
# , [6]
# , [-8, 26]
# ), [4, 6, 8]


def even_numbers(arr,n):
    result = []
    for num in arr[::-1]:
        if len(result) == n: break
        if num%2 == 0:
            result.append(num)
    return result[::-1]


print(even_numbers(arr, n))
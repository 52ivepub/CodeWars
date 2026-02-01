
url = 'https://www.codewars.com/kata/527e4141bb2ea5ea4f00072f/train/python'

n = 12
# ), 51


def compute_sum(n):
    list_num = [i for i in range(1, n + 1)]
    result = []
    for i in list_num:
        if i > 9:
            result.append(sum([int(x) for x in  (str(i))]))
        else:
            result.append(i)
    return sum(result)


print(compute_sum(n))
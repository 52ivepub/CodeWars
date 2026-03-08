
url = ''
n = 10

def compute_sum(n):
    res = []
    for i in range(1, n+1):
        if i > 9:
            res.append(sum([int(char) for char in str(i)]))
        else: res.append(i)
    return sum(res)






print(compute_sum(n))

x = '123'
# print(x.split())
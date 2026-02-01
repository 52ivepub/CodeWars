
url = 'https://www.codewars.com/kata/51675d17e0c1bed195000001/train/python'

digits = '731674765'
# ), 98765

def solution(digits):
    if len(digits) < 6:
        return 0
    sequence = []
    for x , y in enumerate(digits):
        if x + 5 > len(digits):
            break
        sequence.append(int(digits[x:x+5]))
    return max(sequence)



print(solution(digits))
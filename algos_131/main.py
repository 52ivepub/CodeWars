
url = ''

arr = [15, 7, 3, -8]
# ), 'yes, descending'

def is_sorted_and_how(arr):
    if arr == sorted(arr, reverse=True):
        return 'yes, descending'
    if arr == sorted(arr):
        return 'yes, ascending'
    return 'no'


print(is_sorted_and_how(arr))
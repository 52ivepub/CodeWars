from datetime import datetime


url = 'https://www.codewars.com/kata/51675d17e0c1bed195000001/train/python'

entered_code, correct_code, current_date, expiration_date = '123', '123', 'September 5, 2014', 'October 1, 2014'


# ), True


def check_coupon(entered_code, correct_code, current_date, expiration_date):
    if entered_code != correct_code: return False
    # current_day, current_month, current_year = current_date.split()[0], current_date.split()[1].replace(",", ""), current_date.split()[2]
    # expiration_day, expiration_month, expiration_year = expiration_date.split()[0], expiration_date.split()[1].replace(",", ""), expiration_date.split()[2]
    # if int(current_year) > int(expiration_year): return False
    return datetime.strptime(current_date, '%B %d, %Y') >  datetime.strptime(expiration_date, '%B %d, %Y')

    # return True


print(check_coupon(entered_code, correct_code, current_date, expiration_date))



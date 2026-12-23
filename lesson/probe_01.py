# language = input('Введите лучший язык программирования: ')
#
# if language == 'Python':
#     print('True')
# else: print("False")


# age = int(input("your age: "))
#
# if age < 18:
#     print("access denied")
# elif age > 18 and age < 99:
#     print('access is allowed')
# elif age >= 99:
#     print('your old')
# else:
#     print('Your 18 age')
# score = 10
# match score:
#     case s if s >=90:
#         print("excellent")
#     case s if s >=75:
#         print("good")
#     case s if s >=60:
#         print("satisfactory")
#     case _:
#         print("test lose")


is_sunny = input("Сейчас солнечно?: ")
is_weekend = input("Сейчас выходной?: ")
if is_sunny.lower() == "да":
    is_sunny = True
else: is_sunny = False
if is_weekend.lower() == "да":
    is_weekend = True
else: is_weekend = False

if is_sunny and is_weekend: print('Идеальный день для прогулки')
if is_sunny and not is_weekend: print('Погода хорошая но нужно поработать')
if not is_sunny and is_weekend: print('Можно остаться дома и отдолхнуть')
if not is_sunny and not is_weekend: print('Рабочий день с плохой погодой')

#

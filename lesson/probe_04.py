# name = input('Name: ')
# age = input('Age: ')

# print(f'Name: {name},\nAge: {age}')

# message = input()
# # message = ' qwerty '
# message = message.strip()
# if len(message) == 0:
#     print('EMPTY')
# elif 'spam' in message.lower():
#     print('BLOCKED')

s = 'qwerty'
i = 2
if i in range(len(s)):
    print(s[i])
if s[i].lower() == 'e':
    print('True')
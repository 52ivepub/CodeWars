numbers = list(range(6))
print(numbers)

languages = ['Python', 'Scala', "C#"]

for index, word in enumerate(languages):
    if word == 'Python':
        languages.insert(index+1, '1C')
print(languages)
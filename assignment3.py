#task 1
sentence = 'Python is an interesting programming language'

#1
print(len(sentence))
#2
print(sentence[:10:])
#3
print(sentence[-10::])
#4
sentence = sentence.replace('interesting','powerful')
print(sentence)

#5
sentence = sentence.upper()
print(sentence)

#6
print(sentence.lower())

# task2
name = (input('name?')).strip()
surname = (input('surname?')).strip()
age = int(input('age?'))
city = input('city?').strip()
fav_language = input('favorite language?').strip()
hobby = input('hobby?').strip()

print('======= MY PROFILE ======')
print(f'name:{name}\nsurname:{surname}\nage:{age}\ncity:{city}\nfavorite language:{fav_language}\nhobby:{hobby}')
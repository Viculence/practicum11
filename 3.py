import string

print('Введите предложение: ')

sentence = input()

for symbol in string.punctuation:
    sentence = sentence.replace(symbol, '')

words = sentence.split()

print('Список слов: ', words)
import string

print('Введите предложение: ')

sentence = input()

for symbol in string.punctuation:
    sentence = sentence.replace(symbol, '')

all_words = sentence.split()

unique_words = []

for word in all_words:
    if word not in unique_words:
        unique_words.append(word)

print('Список уникальных слов: ', unique_words)
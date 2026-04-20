import string

all_words = []

print('Введите текст (для завершения ввода нажмите Enter на пустой строке):')

while True:
    line = input()
    if line == '':
        break

    line = line.lower()

    for symbol in string.punctuation:
        line = line.replace(symbol, ' ')

    words_in_line = line.split(' ')

    all_words.extend(words_in_line)

word_counts = {}

for word in all_words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1


def get_count(item):
    return item[1]


sorted_items = sorted(word_counts.items(), key=get_count, reverse=True)

print('\nРезультат: ')

for word, count in sorted_items:
    print(word)
# Функция для подсчета букв с отверстиями в одном символе
# Принимает символ, возвращает 1 если буква с отверстием, иначе 0
def count_holes_in_char(char):
    letters_with_holes = {'a', 'b', 'd', 'e', 'g', 'o', 'p', 'q'}

    if char in letters_with_holes:
        return 1
    else:
        return 0


# Функция для подсчета букв с отверстиями в слове
# Принимает слово (строку), возвращает количество букв с отверстиями
def count_holes_in_word(input_word):
    count = 0

    for char in input_word:
        count += count_holes_in_char(char)

    return count


# Функция для подсчета всех (только латинских) букв
# Принимает строку, возвращает количество букв
def count_all_letters(input_text):
    count = 0

    for char in input_text:
        if char.isalpha():
            count += 1

    return count


text = input()
words = text.split()

total_holes = 0

for word in words:
    total_holes += count_holes_in_word(word)

total_letters = count_all_letters(text)

letters_without_holes = total_letters - total_holes

print(total_holes)
print(letters_without_holes)

words_with_two_or_more_holes = []

for word in words:
    holes_count = count_holes_in_word(word)

    if holes_count >= 2:
        words_with_two_or_more_holes.append(word)

print(words_with_two_or_more_holes)
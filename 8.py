# Функция, принимающая аргумент - строку
def sot_characters(text):
    char_list = list(text)
    char_list.sort()
    sorted_text = ''.join(char_list)
    return sorted_text


print('Введите любую строку: ')

user_input = input()

result = sot_characters(user_input)

print('Исходная строка:', user_input)
print('Строка с отсортированными символами:', result)
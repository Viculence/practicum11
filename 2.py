print('Введите целые числа через пробел (одно из них - обязательно 3): ')

user_input = input()

str_list = user_input.split()

numbers = []

for str_number in str_list:
    number = int(str_number)
    numbers.append(number)

print('Исходный список: ', numbers)

numbers.remove(3)

print('Новый список (без 3): ', numbers)
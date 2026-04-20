print('Введите целые числа через пробел: ')

numbers = list(map(int, input().split()))

sum_even = 0

sum_odd = 0

for number in numbers:
    if number % 2 == 0:
        sum_even += number
    else:
        sum_odd += number

print('Список чисел: ', numbers)
print('Сумма четных элементов: ', sum_even)
print('Сумма нечетных элементов: ', sum_odd)
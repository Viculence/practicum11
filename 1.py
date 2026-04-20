numbers = []

print('Введите 10 целых чисел: ')

for i in range(10):
    number = int(input(f'Число {i + 1}: '))

    numbers.append(number)

sums = []

for i in range(9):
    sum_of_neighbors = numbers[i] + numbers[i + 1]

    sums.append(sum_of_neighbors)

print('\nИсходный список: ', numbers)
print('Список из сумм соседних элементов: ', sums)
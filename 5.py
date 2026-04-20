print('Введите целые числа через пробел: ')

numbers = list(map(int, input().split()))

if len(numbers) > 0:
    average = sum(numbers) / len(numbers)
    print("Список чисел:", numbers)
    print("Среднее значение:", average)
else:
    print("Вы не ввели ни одного числа!")
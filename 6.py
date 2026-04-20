print('Введите целое число: ')

number = int(input())

divisors = []

for i in range(1, number + 1):
    if number % i == 0:
        divisors.append(i)

print(f'Список делителей числа {number}', divisors)
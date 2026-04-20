lst = list(map(int, input().split()))
command = input()

direction = command[0]
shift = int(command[1:])

shift = shift % len(lst)

if direction == 'R':
    lst = lst[-shift:] + lst[:-shift]
else:
    lst = lst[shift:] + lst[:shift]

print(lst)
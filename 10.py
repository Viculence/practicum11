lst1 = list(map(int, input().split()))
lst2 = list(map(int, input().split()))

start = int(input())
end = int(input())

elements_to_move = lst1[start:end + 1]
elements_to_move_reversed = elements_to_move[::-1]

lst2.extend(elements_to_move_reversed)
del lst1[start:end + 1]

print(lst1)
print(lst2)
from itertools import permutations

input_data = input()
numbers = sorted(list(map(int, input_data.split())))

for p in permutations(numbers):
    print(" ".join(map(str, p)))

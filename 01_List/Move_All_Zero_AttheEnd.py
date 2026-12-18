numbers = [5, 0, 3, 0, 8, 1, 0, 9]

j = 0

for i in range(len(numbers)):
    if numbers[i] != 0:
        numbers[i], numbers[j] = numbers[j], numbers[i]
        j += 1

print(numbers)



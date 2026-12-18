number = [12,34,56,75,76,87]

largest = number[0]

for i in range(len(number)):
  if number[i] > largest:
    largest= number[i]
print(largest)
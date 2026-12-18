numbers = [5, 0, 3, 0, 8, 1, 0, 9]

reverse= []
for i in range(len(numbers)-1,-1,-1):
  reverse = reverse + [numbers[i]]
print(reverse)
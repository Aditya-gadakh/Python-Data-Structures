num = [1,2,3,4,5]

search = 5

for i in range(len(num)):
  if i == search:
    search = i 
print("index linear search ",search)
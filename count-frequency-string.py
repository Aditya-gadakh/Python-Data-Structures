# text = "Aditya"

# frequency = {}

# for i in text:
#   if  i in frequency:
#     frequency[i] =+1
#   else:
#     frequency[i]=1
# print(frequency)

num = [1,2,4,5,6,6,8,4,5]

taget = 10 

pair =[]

for i in range(len(num)):
  for j in range(i+1,len(num)):
    if num[i] + num[j] == taget:
       pair.append([num[i],num[j]])
print(pair)
nums = [1, 2, 3, 4, 5]

for num in nums:
    if num == 3:
        print('three')
        continue
    print(num)
    
print("-------------------Another example-------------------------")
for num in nums:
    for letter in 'abc':
        print(num, letter)
        
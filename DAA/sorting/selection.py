a = [12,34,2,15,7,4]

for i in  range(len(a)):
    min = i

    for j in range(i+1,len(a)):
        if a[j] < a[min]:
            min = j

    if min != i:
        temp = a[i]
        a[i] = a[min]
        a[min] = temp
        
print(a)
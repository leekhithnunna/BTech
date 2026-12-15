import numpy as np
a = [12,34,2,15,7,4]
k  =  max(a)
count = [0]*(k+1)
b = [0]* len(a)
for num in a:
    count[num]+=1
for i in range(1,k+1):
    count[i]+= count[i-1]
for i in range((len(a)-1),-1,-1):
    b[count[a[i]]-1] = a[i]
    count[a[i]] -= 1
print(b)
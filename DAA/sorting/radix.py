import numpy as np
def count_sort(a,n,pos):
    k = max(a)
    count = [0] * (k + 1)
    b = [0] * len(a)
    for num in a:
        count[(num/pos)%10] += 1
    for i in range(1, k + 1):
        count[i] += count[i - 1]
    for i in range((len(a) - 1), -1, -1):
        b[count[a[(i/pos)%10]] - 1] = a[(i/pos)%10]
        count[a[(i/pos)%10]] -= 1
    print(b)
def radix_sort(a):
    k = max(a)
    pos = 1
    while (k//pos) > 0:
        count_sort(a,len(a),pos)
        pos *=10
a = [12,34,2,15,7,4]
radix_sort(a)

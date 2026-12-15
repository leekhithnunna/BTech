num = int(input("Enter a positive integer: "))

min_squares = [0] + [float('inf')] * num

for target in range(1, num + 1):
    for sq in range(1, int(target ** 0.5) + 1):
        square = sq * sq
        if target >= square:
            min_squares[target] = min(min_squares[target], min_squares[target - square] + 1)

print("Minimum number of perfect squares =", min_squares[num])
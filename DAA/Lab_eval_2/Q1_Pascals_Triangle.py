N = int(input("Enter the number of rows for Pascals Triangle: "))

triangle = []

for row_num in range(N):
    row = [1]
    if triangle:
        last_row = triangle[-1]
        for i in range(1, row_num):
            value = last_row[i - 1] + last_row[i]
            row.append(value)
        row.append(1)
    triangle.append(row)

for row in triangle:
    print(row)

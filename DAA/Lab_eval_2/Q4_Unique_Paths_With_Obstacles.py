m_row = int(input("Enter the no.of rows (m): "))
n_col = int(input("Enter the no.of columns (n): "))
grid = []

print("Enter the grid values (0 for open path, 1 for close):")
for istr in range(m_row):
    row = []
    for jen in range(n_col):

        row.append(int(input("Enter value for cell " + str(istr + 1) + ", " + str(jen + 1) + ":")))
    grid.append(row)

ways = [[0 for _ in range(n_col)] for _ in range(m_row)]

if grid[0][0] == 0:
    ways[0][0] = 1

for row in range(m_row):
    for col in range(n_col):
        if grid[row][col] == 1:
            continue  
        if row > 0:
            ways[row][col] += ways[row - 1][col]
        if col > 0:
            ways[row][col] += ways[row][col - 1]

print("No.of unique paths from top-left to bottom-right:", ways[m_row - 1][n_col - 1])
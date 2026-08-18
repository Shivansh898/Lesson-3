matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix)
print(matrix[0][2])
for i in range(3):
    for j in range(3):
        print(matrix[i][j], end = "  ")

    print("\n")
x = [[1,10,3],[4,5,6]]
y = [[9,28,-234],[4,-5,65]]
sum = [[0,0,0],[0,0,0]]
for i in range(2):
    for j in range(3):
        sum[i][j] = x[i][j] - y[i][j]

for i in range(2):
    for j in range(3):
        print(sum[i][j], end = "  ")

    print("\n")
    
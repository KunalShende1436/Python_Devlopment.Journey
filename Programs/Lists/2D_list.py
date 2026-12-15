matrix = [[1,2,3],[4,5,6],[7,8,9]]
print("Matrix : ",matrix)
# Accessing the elements of the matrix
print("Accessing the elements of the matrix")
print(matrix[0])
print(matrix[1])
print(matrix[2])
print("Accessing the single elements of the matrix")
print(matrix[0][0])
print(matrix[0][1])
print(matrix[0][2])
print(matrix[1][0])
print(matrix[1][1])
print(matrix[1][2])
print(matrix[2][0])
print(matrix[2][1])
print(matrix[2][2])
print("Accessing the elements of the matrix using for loop")
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end=" ")
    print()    
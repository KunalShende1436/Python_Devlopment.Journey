# m*n matrix addition
m = int(input("Enter the rows of matrix1:"))
n = int(input("Enter the columns of matrix1:"))
matrix1 = []
for i in range(m):
    for j in range(n):
        print(f"Enter the ele of matrix1[{i}][{j}]:", end=" ")
        matrix1.append(int(input()))
print("Matrix1 : ",matrix1)
m = int(input("Enter the rows of matrix2:"))
n = int(input("Enter the columns of matrix2:"))
matrix2 = []
for i in range(m):
    for j in range(n):
        print(f"Enter the ele of matrix1[{i}][{j}]:", end=" ")
        matrix2.append(int(input()))        
print("Matrix2 : ",matrix2)  

def mat_add(matrix1 , matrix2):
    result = []
    for i in range(len(matrix1)):
        result.append(matrix1[i] + matrix2[i])  
    print("Resultant Matrix : ",result)

mat_add(matrix1 , matrix2)            
m = int(input("Enter the rows of matrix1:"))
n = int(input("Enter the columns of matrix1:"))
matrix1 = []
for i in range(0,m):
    row = []
    for j in range(0,n):
        
        print(f"Enter the ele of matrix1[{i}][{j}]:", end=" ")
        row.append(int(input()))
    matrix1.append(row)
def star_upper_triangle(matrix1):
    for i in range(0,m):
        for j in range(0,n):
            if j >= i:
                print(matrix1[i][j] , end=" ")
            else:
                print("*", end=" ")     
        print()        
    print("Upper Triangle of the Matrix : ",matrix1)
star_upper_triangle(matrix1)                   
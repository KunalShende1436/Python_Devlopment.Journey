mat = [[1,2,3],[4,5,6],[7,8,9]]
rows = len(mat)
cols = len(mat[0])
for i in range(rows):
    for j in range(cols):
        if i == j:
            print("*",end= " ")
        else:
            print(mat[i][j],end= " ")
    print()            
print("Diagonal of the Matrix : ",mat)
print("print diagonal elements of the matrix")
rows = len(mat)
cols = len(mat[0])
for i in range(rows):
    for j in range(cols):
        if i == j:
            print(mat[i][j],end= " ")
        else:
            print("*",end= " ")        
    print()
            
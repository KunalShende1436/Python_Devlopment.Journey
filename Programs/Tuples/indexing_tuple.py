my_tuple = (1,2,3,"Hello", 4.5, True)
print(my_tuple[0])
print(my_tuple[-1])

n= len(my_tuple)
for i in range(n):
    print(my_tuple[i] , end=" ")
    
print("Printing Tuple in reverse order")    
for i in range(n-1,-1,-1):
    print(my_tuple[i] , end=" ")

print("\nPrinting Tuple in reverse order using slicing")
print(my_tuple[::-1])    
    
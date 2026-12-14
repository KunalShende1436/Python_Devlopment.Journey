list1 = [11, 22, 33, 44, 55, 66, 77, 88, 99]

# Looping through list using while loop
i = 0
while i < len(list1):
    print(list1[i] , end= " ")
    i+=1
print("\nReverse order of list is: ")
i= len(list1)-1
while i>=0:
    print(list1[i] , end= " ")
    i-=1    
    
# Looping through list using for loop  
print("\nForward order of list is: ")
for i in range(0, len(list1)):
    print(list1[i], end=" ")
print("|nAnother way to loop through list is: ")    
for i in list1:
    print(i,end=" ")
print("\nReverse order of list is: ")
for i in range(len(list1)-1,-1,-1):
    print(list1[i], end=" ")
print("\nAnother way to loop through list in reverse order is: ")
print(list1[::-1])        
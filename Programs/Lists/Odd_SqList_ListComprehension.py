n = int(input("Enter the n :"))
oddlist = [ i**2 for i in range(1,n+1) if i % 2 !=0]
print(oddlist)

# Even List using List Comprehension
evenlist = [ i**2 for i in range(1,n+1) if i % 2 ==0]
print(evenlist)
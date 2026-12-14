list1=[35, 12, 45, 67, 89, 23]
print("Checking if the list is sorted or not: ")
print(f"List: {list1}")
for i in range(len(list1)-1):
    if list1[i] > list1[i+1]:
        print("List is not sorted.")
        break
    else:
        print("List is sorted.")
        break
list1=[12, 23, 35, 45, 67, 89]
print("\nAnother example of checking if a list is sorted or not: ")    
print(f"List: {list1}")
for i in range(len(list1)-1):
    if list1[i] > list1[i+1]:
        print("List is not sorted.")
        break
    else:
        print("List is sorted.")
        break    
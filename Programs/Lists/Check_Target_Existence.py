list1=[1,2,3,4,5,6,7,8,9,10]
target = int(input("Enter the target number to check its existence in the list: "))
for i in list1:
    if i == target:
        print(f"{target} exists in the list.")
        break
else:
    print(f"{target} does not exist in the list.")
# my_tuple= 1,2,3,4
# print(my_tuple)
# print(type(my_tuple))
# my_tuple= 1,
# print(my_tuple)
# print(type(my_tuple))

a,b,c,d= 1,2,3,4
print(a)
print(b)
print(c)
print(d)

# Find min & max of the list 
def min_max(list1):
    mini=min(list1)
    maxi=max(list1)
    return mini,maxi #returning multiple values as tuple(unpacking)

list1=[1,2,3,4,5,6,7,8,9]
print(f"list={list1}")
min,max=min_max(list1) #collecting multiple values as tuple(packing)
print(f"min={min} max={max}")
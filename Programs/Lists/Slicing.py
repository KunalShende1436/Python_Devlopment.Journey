lst=[11,22,33,100,44,55,66,77,88,99]
print(lst)
print(lst[1:6:1]) # start from index 1 to 6 with step 1
print(lst[0:len(lst):3]) # start from index 0 to length of list with step 3
print(lst[::-1]) # reverse the list
print(lst[1::]) # start from index 1 to end of list
print(lst[::2]) # start from index 0 to end of list with step 2
print(lst[1:6:2]) # start from index 1 to 6 with step 2
print(f"length={len(lst)}") # length of list
print(lst[9:3:-1]) # start from index 9 to 3 with step -1
print(lst[::-2]) # start from index 0 to end of list with step -2
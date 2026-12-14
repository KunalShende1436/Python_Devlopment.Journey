Fruits = [ "Apple", "Banana", "Cherry", "Date", "Elderberry", "Fig", "Grape", "Honeydew"]
print(Fruits)
print("Apending a new fruit to the list Jackfruit")
Fruits.append("Jackfruit") # Adding a new fruit to the list
print(Fruits)
print("Inserting a new fruit at index 2 Kiwi")
Fruits.insert(2, "Kiwi") # Inserting a fruit at index 2
print(Fruits)
print("Removing a fruit from the list Date")
Fruits.remove("Date") # Removing a fruit from the list
print(Fruits)
print("Removing the last fruit from the list")
Fruits.pop() # Removing the last fruit from the list
print(Fruits)
popele= Fruits.pop(3) # Removing the fruit at index 3
print(f"Removed fruit is: {popele}")
print(Fruits)
print("Sorting the list of fruits in ascending order")
Fruits.sort() # Sorting the list of fruits in ascending order
print(Fruits)
print("Sorting the list of fruits in descending order")
Fruits.sort(reverse=True) # Sorting the list of fruits in descending order
print(Fruits)
print("Reversing the list of fruits")
Fruits.reverse() # Reversing the list of fruits
print(Fruits)
print("Finding the index of a fruit in the list")
Fruits.index("Banana") # Finding the index of a fruit in the list
print(f"Index of Banana is: {Fruits.index('Banana')}")
Fruits.append("Apple") # Adding another Apple to the list
Fruits.count("Apple") # Counting the number of occurrences of a fruit in the list
print(f"Number of occurrences of Apple in the list is: {Fruits.count('Apple')}")

new_fruits = Fruits.copy() # Creating a copy of the list of fruits
print(f"Copy of the list of fruits is: {new_fruits}")
print("Clearing the list of fruits")
Fruits.clear() # Clearing the list of fruits
print(f"List of fruits after clearing is: {Fruits}")
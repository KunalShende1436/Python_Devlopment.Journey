Subjects = {"English" : 86,"Maths" : 90,"Science" : 85,"History" : 80}

Key =input("Enter the key to search: ")

def search_key(Subjects,Key):
    if Key in Subjects:
        print("Key is present in the dictionary") 
        print(Key,":",Subjects[Key])
    else:
        print("Key is not present in the dictionary")    

search_key(Subjects,Key)        
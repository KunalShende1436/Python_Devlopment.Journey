Student = {"Kunal": 1, "Rohit": 2, "Ayush": 3}
print(Student)
#updating the value of existing key
Student["Kunal"] = 4
print(Student)
#Adding new key value pair
Student["Shivam"] = 5
print(Student)

Student.update({"Ketan": 6})
print(Student)
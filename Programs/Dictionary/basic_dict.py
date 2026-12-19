marks ={"maths":85,"sci": 86,"eng": 90}
print(marks)
print(type(marks))

# To acesss Elements
print(marks)
print(marks["maths"])
print(marks.get("sci"))
print(marks.get("history",-1)) # it will return None if key is not present
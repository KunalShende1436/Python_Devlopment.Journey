markslist=[45, 67, 89, 90, 78, 56, 34, 23, 12, 10]
# Using List Comprehension to get the marks greater than 75
print("Using List Comprehension to get the marks greater than 75")
marks_more_than_75  = [marks for marks in markslist if marks > 75]
print(marks_more_than_75)

# Using List Comprehension to get the marks greater than 50
print("Using List Comprehension to get the marks greater than 50")
marks_more_than_50  = [marks for marks in markslist if marks > 50]
print(marks_more_than_50)
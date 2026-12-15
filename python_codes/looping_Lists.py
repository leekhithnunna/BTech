course = ['history','maths','physics','computers']

for sub in course: #It will print our items one-by-one in list
 print(sub)
print("-----------------------------------------------------------------------")
for index, sub in enumerate(course):
    print(index, sub)
print("---------------------------------------------------------------")
for index, sub in enumerate(course,):
    print(index+1, sub)
print("---------------------------------------------------------------------")
join_str = ' - '.join(course)
print(join_str)

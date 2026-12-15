student = {'name': 'Leekhith Nunna', 'age': 17, 'courses': ['C', 'Java', 'HTML', 'CSS', 'JS']}

print(student)
print(student['courses'])
print(student['name'])
print(student['age'])
print(len(student))

print("------------Let's enter into Get() Method-------------------------")

print(student.get('name', 'Not found'))
print(student.get('branch', 'Not found'))

print("-----------------Updated list--------------------------------")

student['age'] = 18
print(student)

student.update({'name': 'Leekhith sri krishna Nunna', 'age': 18, 'courses': ['C', 'Java', 'Fornt end']})
print(student)

print("-------------------To delect the list----------------------------")

#del student['age']
#print(student)

age = student.pop('age') #above one is another method of delect only one will work one one code 
print(age)

print("----------------------------To display keys and values in a list-----------------------------")
print(student.keys())
print(student.values())
print(student.items())

print("-------------------to print one,after,another--------------------------")
for key,values in student.items():
    print(key, ": ", values)

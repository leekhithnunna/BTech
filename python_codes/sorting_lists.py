print("----------------------------sorting list from A.O & D.O---------------------------------------------")
course = ['hist','math','phy','comp']
num = [1, 5, 2, 4, 3]

course.sort(reverse=True) #Remove "reverse=True" for A.O
num.sort(reverse=True) #Remove "reverse=True" for A.O

print(course)
print(num)




#------------------------------------------------------------------------------------------------------
print("----------------------------How to use pop---------------------------------------------")





sub = ['hist','math','phy','comp']
#num = [1, 5, 2, 4, 3]

what_is_removed_one = sub.pop()

print(sub)
print(what_is_removed_one)




#---------------------------------------------------------------------------------------------------------------
print("--------------------------Function for sorting-------------------------------------")






fruits = ['mango','banana','apple','kivi','grapes']

final = sorted(fruits)
print(final)

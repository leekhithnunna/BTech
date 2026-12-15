cs_courses = {'Hist', 'Math', 'Phy', 'Comp'}
arts_courses = {'Arts', 'Hist', 'Phy', 'Desgin'}

print(cs_courses)
print(arts_courses)
print("---------------------insertion------------------------------")
#common ga unnavi print avuthayi
print(cs_courses.intersection(arts_courses))
print("#----------------------difference---------------------------")
#opposite to insertion and only print list-1 (cs_courses)
print(cs_courses.difference(arts_courses))
print("----------------------uinion---------------------------------")
#2 lists lo common ga unnavi print avavu kani repect avavu
print(cs_courses.union(arts_courses))

with open('Leekhith Nunna.txt','r') as f:
    f_cont = f.read()
    print(f_cont)

print("-----------------Lines------------------------------")

f_cont = f.readline() #It will print some lines seperately
f_cont = f.readlines() #It will gets an evevy element in the List

print(f_cont)
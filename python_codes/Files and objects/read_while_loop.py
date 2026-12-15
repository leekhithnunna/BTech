with open('Leekhith Nunna.txt','r') as f:
    size_to_read = 100
    f_cont = f.read(size_to_read)

    while len(f_cont) > 0:
        print(f_cont, end='||')
        f_cont = f.read(size_to_read)

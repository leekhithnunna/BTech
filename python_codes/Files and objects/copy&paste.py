with open('old.txt','r') as rf: #for pictures 'r' --> 'rb'
    with open('new.txt','w') as wf: #for pictures 'w' --> 'wb'
        for line in rf:
            wf.write(line)
            
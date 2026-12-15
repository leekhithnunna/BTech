import threading
import time

flag = [False, False]  
turn = 0  

def critical_section(nexus_id):
    print("Nexus {} in the critical section".format(nexus_id + 1))
    time.sleep(1) 
    print("Nexus {} has exited to critical section".format(nexus_id + 1))

def nexus(nexus_id):
    global turn
    other_nexus = 1 - nexus_id  

    for _ in range(5): 
        flag[nexus_id] = True 
        turn = other_nexus    

        while flag[other_nexus] and turn == other_nexus:
            pass 

        critical_section(nexus_id)

        flag[nexus_id] = False  

        print("Nexus {} in the remainder section.".format(nexus_id + 1))
        time.sleep(1) 

user_choice = int(input("Enter which Nexus execute first (0 --> Nexus1, 1 --> Nexus2): "))

if user_choice == 0:
    turn = 0
    print("Nexus1 will enter the critical section first")
elif user_choice == 1:
    turn = 1
    print("Nexus2 will enter the critical section first")
else:
    print("Invalid choice! Defaulting to Nexus1 to go first")
    turn = 0

if turn == 0:
    thread_nexus1 = threading.Thread(target=nexus, args=(0,))
    thread_nexus2 = threading.Thread(target=nexus, args=(1,))
else:
    thread_nexus1 = threading.Thread(target=nexus, args=(1,))
    thread_nexus2 = threading.Thread(target=nexus, args=(0,))

thread_nexus1.start()
thread_nexus2.start()
thread_nexus1.join()
thread_nexus2.join()

print("both Nexus tasks have completed")

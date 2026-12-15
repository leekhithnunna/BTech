import threading
import time

# Flags to indicate if a thread wants to enter the critical section
flag = [False, False]  

# Variable to indicate whose turn it is to enter the critical section
turn = 0  

# Function to simulate the critical section
def critical_section(nexus_id):
    print(f"Nexus {nexus_id + 1} in the critical section")
    time.sleep(1)  # Simulate some work in the critical section
    print(f"Nexus {nexus_id + 1} has exited the critical section")

# Function representing the logic for each Nexus (thread)
def nexus(nexus_id):
    global turn
    other_nexus = 1 - nexus_id  # The ID of the other thread (0 becomes 1, and vice versa)

    for _ in range(5):  # Each thread tries to enter the critical section 5 times
        # Signal that this thread wants to enter the critical section
        flag[nexus_id] = True  

        # Pass control to the other thread
        turn = other_nexus    

        # Busy-wait until the other thread is done or it’s this thread's turn
        while flag[other_nexus] and turn == other_nexus:
            pass 

        # Enter the critical section
        critical_section(nexus_id)

        # Signal that this thread is leaving the critical section
        flag[nexus_id] = False  

        # Simulate the remainder section (non-critical work)
        print(f"Nexus {nexus_id + 1} in the remainder section.")
        time.sleep(1)  # Simulate work in the remainder section

# Prompt user to decide which Nexus (thread) executes first
user_choice = int(input("Enter which Nexus execute first (0 --> Nexus1, 1 --> Nexus2): "))

# Set the initial turn based on user input
if user_choice == 0:
    turn = 0
    print("Nexus1 will enter the critical section first")
elif user_choice == 1:
    turn = 1
    print("Nexus2 will enter the critical section first")
else:
    print("Invalid choice! Defaulting to Nexus1 to go first")
    turn = 0

# Create the threads for Nexus1 and Nexus2 based on the initial turn
if turn == 0:
    thread_nexus1 = threading.Thread(target=nexus, args=(0,))
    thread_nexus2 = threading.Thread(target=nexus, args=(1,))
else:
    thread_nexus1 = threading.Thread(target=nexus, args=(1,))
    thread_nexus2 = threading.Thread(target=nexus, args=(0,))

# Start the threads
thread_nexus1.start()
thread_nexus2.start()

# Wait for both threads to finish execution
thread_nexus1.join()
thread_nexus2.join()

# Notify that both threads have completed their tasks
print("Both Nexus tasks have completed")

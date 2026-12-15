# Burst Times: [10, 4, 8, 13, 5]
# Arrival Times: [0, 3, 5, 7, 10]

def SJF(processes, n, burst_time, arrival_time):
    waiting_time = [0] * n
    turnaround_time = [0] * n
    complete = [False] * n
    current_time = 0
    completed_processes = 0

    while completed_processes < n:
        # Find the process with the minimum burst time that has arrived and is not yet completed
        idx = -1
        min_burst = float('inf')

        for i in range(n):
            if (arrival_time[i] <= current_time) and (not complete[i]) and (burst_time[i] < min_burst):
                min_burst = burst_time[i]
                idx = i

        if idx == -1:  # If no process is available, increment the current time
            current_time += 1
        else:
            # Process the selected process
            current_time += burst_time[idx]
            waiting_time[idx] = current_time - burst_time[idx] - arrival_time[idx]
            turnaround_time[idx] = current_time - arrival_time[idx]
            complete[idx] = True
            completed_processes += 1

    total_waiting_time = sum(waiting_time)
    total_turnaround_time = sum(turnaround_time)

    print("Processes Arrival Time Burst Time Waiting Time Turnaround Time")
    for i in range(n):
        print(" ", processes[i], "\t\t", arrival_time[i], "\t\t", burst_time[i], "\t\t", waiting_time[i], "\t\t", turnaround_time[i])

    print("\nAverage waiting time =", total_waiting_time / n)
    print("Average turnaround time =", total_turnaround_time / n)


processes = [1, 2, 3, 4, 5]
n = len(processes)
burst_time = [10, 4, 8, 13, 5]
arrival_time = [0, 3, 5, 7, 10]

SJF(processes, n, burst_time, arrival_time)

# Processes Arrival Time Burst Time Waiting Time Turnaround Time
#  1              0               10              0               10
#  2              3               4               7               11
#  3              5               8               14              22
#  4              7               13              20              33
#  5              10              5               4               9

# Average waiting time = 9.0
# Average turnaround time = 17.0
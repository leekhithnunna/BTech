# Burst Times: [10, 4, 8, 13, 5]
# Arrival Times: [1, 3, 5, 7, 10]

def FCFS(processes, n, burst_time, arrival_time):
    waiting_time = [0] * n
    turnaround_time = [0] * n
    start_time = [0] * n

    start_time[0] = arrival_time[0]
    waiting_time[0] = 0

    for i in range(1, n):

        start_time[i] = max(arrival_time[i], start_time[i - 1] + burst_time[i - 1])
        waiting_time[i] = start_time[i] - arrival_time[i]

    for i in range(n):
        turnaround_time[i] = burst_time[i] + waiting_time[i]

    total_waiting_time = sum(waiting_time)
    total_turnaround_time = sum(turnaround_time)

    print("Processes Arrival Time Burst Time Waiting Time Turnaround Time")
    for i in range(n):
        print(" ", i + 1, "\t\t", arrival_time[i], "\t\t", burst_time[i], "\t\t", waiting_time[i], "\t\t", turnaround_time[i])

    print("\nAverage waiting time =", total_waiting_time / n)
    print("Average turnaround time =", total_turnaround_time / n)

processes = [1, 2, 3, 4, 5]
n = len(processes)
burst_time = [3, 6, 4, 5,2]
arrival_time = [0, 2, 4, 6, 8]

FCFS(processes, n, burst_time, arrival_time)

# Processes Arrival Time Burst Time Waiting Time Turnaround Time
#  1              1               10              0               10
# 2              3               4               8               12
#  3              5               8               10              18
#  4              7               13              16              29
#  5              10              5               26              31

# Average waiting time = 12.0
# Average turnaround time = 20.0

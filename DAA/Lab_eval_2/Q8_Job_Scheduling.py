import heapq

class Task:
    def __init__(self, task_id, deadline, profit):
        self.task_id = task_id
        self.deadline = deadline
        self.profit = profit

    def __repr__(self):
        return f"({self.task_id}, D={self.deadline}, P={self.profit})"

class Node:
    def __init__(self, level, profit, time, schedule):
        self.level = level        
        self.profit = profit      
        self.time = time          
        self.schedule = schedule  

    def __lt__(self, other):
        return self.profit > other.profit  

def bound(node, tasks, max_deadline):
    remaining_time = max_deadline - node.time
    bound_profit = node.profit
    idx = node.level + 1
    while idx < len(tasks) and remaining_time > 0:
        if tasks[idx].deadline > node.time:
            bound_profit += tasks[idx].profit
            remaining_time -= 1
        idx += 1
    return bound_profit

def job_scheduling_branch_and_bound(tasks):

    tasks.sort(key=lambda x: x.profit, reverse=True)
    max_deadline = max(task.deadline for task in tasks)

    pq = []
    root = Node(-1, 0, 0, [])
    heapq.heappush(pq, (-bound(root, tasks, max_deadline), root))

    max_profit = 0
    best_schedule = []

    while pq:
        _, current = heapq.heappop(pq)

        if current.level == len(tasks) - 1:
            continue

        next_level = current.level + 1
        next_task = tasks[next_level]

        if current.time < next_task.deadline:
            incl_schedule = current.schedule + [next_task]
            incl_node = Node(
                next_level,
                current.profit + next_task.profit,
                current.time + 1,
                incl_schedule
            )
            if incl_node.profit > max_profit:
                max_profit = incl_node.profit
                best_schedule = incl_node.schedule
            heapq.heappush(pq, (-bound(incl_node, tasks, max_deadline), incl_node))

        excl_node = Node(next_level, current.profit, current.time, current.schedule)
        heapq.heappush(pq, (-bound(excl_node, tasks, max_deadline), excl_node))

    print("Scheduled Jobs Summary (Using Branch and Bound):")
    print("Order | Task ID | Deadline | Profit")
    print("------------------------------------")
    for i, task in enumerate(best_schedule):
        print(f"  {i+1}   |   {task.task_id}    |    {task.deadline}     |   {task.profit}")
    print("------------------------------------")
    print("Total Profit Earned:", max_profit)

def main():
    task_list = [
        Task('T1', 2, 60),
        Task('T2', 1, 100),
        Task('T3', 3, 20),
        Task('T4', 2, 40),
        Task('T5', 1, 20)
    ]

    job_scheduling_branch_and_bound(task_list)

main()
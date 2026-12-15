from collections import deque

def run_rr(processes, quantum):
    n = len(processes)
    # Initial sort by arrival and PID
    processes.sort(key=lambda x: (x.arrival_time, x.pid))
    
    ready_queue = deque()
    current_time = 0
    completed = 0
    gantt_data = []
    logs = []
    added_to_queue = [False] * n

    def check_arrivals():
        for i in range(n):
            if not added_to_queue[i] and processes[i].arrival_time <= current_time:
                ready_queue.append(processes[i])
                added_to_queue[i] = True

    check_arrivals()

    while completed < n:
        if not ready_queue:
            current_time += 1
            check_arrivals()
            continue
            
        p = ready_queue.popleft()
        
        if p.response_time == -1:
            p.response_time = current_time - p.arrival_time
            logs.append(f"t={current_time}: {p.pid} starts running")

        # Time slice logic 
        exec_time = min(p.remaining_time, quantum)
        start_t = current_time
        
        # Advance time step by step to catch arrivals during execution
        for _ in range(exec_time):
            current_time += 1
            p.remaining_time -= 1
            check_arrivals()
            
        gantt_data.append((p.pid, start_t, current_time))
        
        if p.remaining_time > 0:
            ready_queue.append(p) # Back to queue 
            logs.append(f"t={current_time}: {p.pid} quantum expired (preempted)")
        else:
            p.completion_time = current_time
            p.turnaround_time = p.completion_time - p.arrival_time
            p.waiting_time = p.turnaround_time - p.burst_time
            completed += 1
            logs.append(f"t={current_time}: {p.pid} completed")

    return processes, gantt_data, logs
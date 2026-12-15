def run_sjf(processes):
    n = len(processes)
    current_time = 0
    completed = 0
    gantt_data = []
    logs = []
    is_finished = [False] * n

    while completed < n:
        # Filter processes that have arrived and aren't finished
        available = [i for i, p in enumerate(processes) 
                     if p.arrival_time <= current_time and not is_finished[i]]
        
        if not available:
            current_time += 1
            continue
            
        # Pick the one with the shortest burst time (tie-break by PID)
        idx = min(available, key=lambda i: (processes[i].burst_time, processes[i].pid))
        p = processes[idx]
        
        p.start_time = current_time
        p.response_time = p.start_time - p.arrival_time
        logs.append(f"t={current_time}: {p.pid} starts running")
        
        start = current_time
        current_time += p.burst_time
        p.completion_time = current_time
        
        p.turnaround_time = p.completion_time - p.arrival_time
        p.waiting_time = p.turnaround_time - p.burst_time
        
        gantt_data.append((p.pid, start, current_time))
        logs.append(f"t={current_time}: {p.pid} completed")
        
        is_finished[idx] = True
        completed += 1

    return processes, gantt_data, logs
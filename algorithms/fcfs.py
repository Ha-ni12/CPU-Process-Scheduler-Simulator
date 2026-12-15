def run_fcfs(processes):
    # Sort by arrival time, then by PID for ties
    processes.sort(key=lambda x: (x.arrival_time, x.pid))
    
    current_time = 0
    gantt_data = []
    logs = []

    for p in processes:
        if current_time < p.arrival_time:
            current_time = p.arrival_time
        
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

    return processes, gantt_data, logs
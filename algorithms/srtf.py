def run_srtf(processes):
    n = len(processes)
    current_time = 0
    completed = 0
    last_pid = None
    gantt_data = []
    logs = []
    
    # Initialize remaining time if not already done
    for p in processes:
        p.remaining_time = p.burst_time

    while completed < n:
        # Get all processes that have arrived and are not finished
        available = [p for p in processes if p.arrival_time <= current_time and p.remaining_time > 0]
        
        if not available:
            current_time += 1
            continue
            
        # Pick process with shortest remaining time. Tie-break by PID
        current_p = min(available, key=lambda x: (x.remaining_time, x.pid))
        
        # Track response time (first time it hits the CPU)
        if current_p.response_time == -1:
            current_p.response_time = current_time - current_p.arrival_time
            current_p.start_time = current_time
            logs.append(f"t={current_time}: {current_p.pid} starts running")
            
        # Handle Gantt chart segments and preemption
        if last_pid != current_p.pid:
            if last_pid is not None:
                gantt_data[-1] = (gantt_data[-1][0], gantt_data[-1][1], current_time)
                logs.append(f"t={current_time}: {current_p.pid} preempts {last_pid}")
            gantt_data.append([current_p.pid, current_time, None])
        
        current_p.remaining_time -= 1
        current_time += 1
        last_pid = current_p.pid
        
        # Logic for process completion
        if current_p.remaining_time == 0:
            current_p.completion_time = current_time
            current_p.turnaround_time = current_p.completion_time - current_p.arrival_time
            current_p.waiting_time = current_p.turnaround_time - current_p.burst_time
            completed += 1
            logs.append(f"t={current_time}: {current_p.pid} completed")
            
    gantt_data[-1][2] = current_time
    return processes, gantt_data, logs
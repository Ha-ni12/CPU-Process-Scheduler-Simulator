def calculate_averages(processes):
    """Computes averages for Turnaround, Waiting, and Response times."""
    n = len(processes)
    if n == 0:
        return 0.0, 0.0, 0.0
    
    # Calculate averages
    avg_turnaround = sum(p.turnaround_time for p in processes) / n
    avg_waiting = sum(p.waiting_time for p in processes) / n
    avg_response = sum(p.response_time for p in processes) / n
    
    return avg_turnaround, avg_waiting, avg_response

def print_stats_table(processes):
    """Prints a formatted table of metrics for each process."""
    header = f"{'PID':<6} {'Arr':<5} {'Burst':<7} {'Compl':<7} {'Turnaround':<12} {'Waiting':<9} {'Response':<9}"
    print("\n" + header)
    print("-" * len(header))
    
    # Sort processes by PID
    sorted_p = sorted(processes, key=lambda x: x.pid)
    
    for p in sorted_p:
        print(f"{p.pid:<6} {p.arrival_time:<5} {p.burst_time:<7} {p.completion_time:<7} "
            f"{p.turnaround_time:<12} {p.waiting_time:<9} {p.response_time:<9}")

def print_comparison_table(results_dict):
    """Prints a summary comparison of all algorithms."""
    header = f"{'Algorithm':<15} {'Avg. Turnaround':<18} {'Avg. Waiting':<15} {'Avg. Response':<15}"
    print("\nAlgorithm Comparison Summary:")
    print(header)
    print("-" * len(header))
    
    for algo, metrics in results_dict.items():
        print(f"{algo:<15} {metrics[0]:<18.2f} {metrics[1]:<15.2f} {metrics[2]:<15.2f}")
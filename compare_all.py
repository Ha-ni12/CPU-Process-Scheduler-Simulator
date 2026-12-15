import os
import matplotlib.pyplot as plt
from utils.parser import parse_input
from utils.statistics import calculate_averages
# Import all algorithms
from algorithms.fcfs import run_fcfs
from algorithms.sjf import run_sjf
from algorithms.srtf import run_srtf
from algorithms.rr import run_rr
from algorithms.priority_np import run_priority_np
from algorithms.priority_p import run_priority_p

def save_graphs(algorithms, waiting_times, turnaround_times):
    if not os.path.exists('graphs'):
        os.makedirs('graphs')

    # Graph A: Average Waiting Time
    plt.figure(figsize=(10, 6))
    plt.bar(algorithms, waiting_times, color='skyblue')
    plt.xlabel("Algorithm")
    plt.ylabel("Average Waiting Time")
    plt.title("Average Waiting Time vs Algorithm")
    plt.savefig("graphs/waiting.png")
    plt.close()

    # Graph B: Average Turnaround Time
    plt.figure(figsize=(10, 6))
    plt.bar(algorithms, turnaround_times, color='salmon')
    plt.xlabel("Algorithm")
    plt.ylabel("Average Turnaround Time")
    plt.title("Average Turnaround Time vs Algorithm")
    plt.savefig("graphs/turnaround.png")
    plt.close()

def main():
    input_file = "processes.txt"
    quantum = 4
    
    # Define the algorithms to run
    algos = {
        'FCFS': run_fcfs,
        'SJF': run_sjf,
        'SRTF': run_srtf,
        'RR': run_rr,
        'PRIO_NP': run_priority_np,
        'PRIO_P': run_priority_p,
    }
    
    results_summary = {}

    print(f"{'Algorithm':<12} | {'Avg Turnaround':<15} | {'Avg Waiting':<15} | {'Avg Response':<15}")
    print("-" * 65)

    for name, func in algos.items():
        # Reload processes fresh for every run
        processes = parse_input(input_file)
        
        # RR requires an extra argument
        if name == 'RR':
            res, _, _ = func(processes, quantum)
        else:
            res, _, _ = func(processes)
            
        avg_t, avg_w, avg_r = calculate_averages(res)
        results_summary[name] = (avg_t, avg_w, avg_r)
        
        print(f"{name:<12} | {avg_t:<15.2f} | {avg_w:<15.2f} | {avg_r:<15.2f}")

    # Generate the PNGs
    names = list(results_summary.keys())
    waits = [results_summary[k][1] for k in names]
    turns = [results_summary[k][0] for k in names]
    
    save_graphs(names, waits, turns)
    print("\n[Success] Graphs saved to scheduler/graphs/")

if __name__ == "__main__":
    main()
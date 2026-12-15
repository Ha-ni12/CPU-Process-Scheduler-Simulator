import argparse
import sys
import os

# local modules
from utils.parser import parse_input
from utils.statistics import calculate_averages, print_stats_table, print_comparison_table
from utils.gantt import print_ascii_gantt
# Algorithm imports
from algorithms.fcfs import run_fcfs
from algorithms.sjf import run_sjf
from algorithms.srtf import run_srtf
from algorithms.rr import run_rr
from algorithms.priority_np import run_priority_np
from algorithms.priority_p import run_priority_p

def main():
    # Command-Line Interface setup CLI
    parser = argparse.ArgumentParser(description="CENG 301 CPU Process Scheduling Simulator")
    
    # Required arguments
    parser.add_argument("--input", required=True, help="Path to the process description file (processes.txt)")
    parser.add_argument("--algo", required=True, 
                        choices=['FCFS', 'SJF', 'SRTF', 'RR', 'PRIO_NP', 'PRIO_P'],
                        help="Scheduling algorithm to use")
    parser.add_argument("--quantum", type=int, help="Time quantum for RR (required if --algo RR)")

    args = parser.parse_args()

    # Validation for Round Robin quantum
    if args.algo == 'RR' and args.quantum is None:
        parser.error("--algo RR requires --quantum Q")

    # Parse Input
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        sys.exit(1)
        
    processes = parse_input(args.input)

    # Execute Selected Algorithm
    print(f"\nRunning {args.algo} Simulation...")
    
    if args.algo == 'FCFS':
        results, gantt_data, logs = run_fcfs(processes)
    elif args.algo == 'SJF':
        results, gantt_data, logs = run_sjf(processes)
    elif args.algo == 'SRTF':
        results, gantt_data, logs = run_srtf(processes)
    elif args.algo == 'RR':
        results, gantt_data, logs = run_rr(processes, args.quantum)
    elif args.algo == 'PRIO_NP':
        results, gantt_data, logs = run_priority_np(processes)
    elif args.algo == 'PRIO_P':
        results, gantt_data, logs = run_priority_p(processes)

    # Required Outputs
    
    # Execution Log
    print("\n--- Execution Log ---")
    for entry in logs:
        print(entry)

    # ASCII Gantt Chart
    print_ascii_gantt(gantt_data)

    # Per-Process Statistics
    print_stats_table(results)
    
    # Averages
    avg_t, avg_w, avg_r = calculate_averages(results)
    print(f"\nAverage Turnaround Time: {avg_t:.2f}")
    print(f"Average Waiting Time: {avg_w:.2f}")
    print(f"Average Response Time: {avg_r:.2f}")
    
    # Total Context Switches
    cs_count = max(0, len(gantt_data) - 1)
    print(f"Total Context Switches: {cs_count}")
if __name__ == "__main__":
    main()
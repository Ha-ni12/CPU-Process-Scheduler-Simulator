import sys

class Process:
    def __init__(self, pid, arrival_time, burst_time, priority):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority
        
        # State variables for simulation
        self.remaining_time = burst_time
        self.start_time = None
        self.completion_time = 0
        self.waiting_time = 0
        self.turnaround_time = 0
        self.response_time = -1

def parse_input(file_path):
    processes = []
    try:
        with open(file_path, 'r') as f:
            for line in f:
                line = line.strip()
                # Rule: Ignore lines starting with # 
                if not line or line.startswith('#'):
                    continue
                
                # Rule: Fields separated by whitespace
                parts = line.split()
                if len(parts) == 4:
                    pid = parts[0]
                    arrival = int(parts[1])
                    burst = int(parts[2])
                    priority = int(parts[3])
                    processes.append(Process(pid, arrival, burst, priority))
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        sys.exit(1)
    except ValueError:
        print("Error: Invalid data format in input file. Ensure times/priority are integers.")
        sys.exit(1)
        
    return processes
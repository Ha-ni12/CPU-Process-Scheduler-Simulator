# CENG 301 CPU Process Scheduling Simulator

## Student Information

- **Name:** Hani Saleh Ali Saad Al-Shalal
- **Student ID:** 210204906
- **Section:** 3

## Project Overview

This project is a CPU Process Scheduling Simulator implemented in Python 3. It simulates the execution of processes using various scheduling algorithms to demonstrate how Operating Systems manage CPU resources. The simulator accepts a list of processes with arrival times, burst times, and priorities, and produces detailed execution logs, ASCII Gantt charts, and statistical comparisons.

## Requirements

- **Language:** Python 3.x
- **Dependencies:** `matplotlib` (used for generating comparison graphs).
- **OS:** Windows

## How to Run

To run the simulator, open a terminal in the project directory and use the `scheduler.py` script.

**Basic Command Format:**

```bash
python scheduler.py --input processes.txt --algo [ALGO_NAME] [--quantum Q]
```

## Implemented Algorithms

1.  **FCFS (First-Come First-Served):** Non-preemptive. Processes are executed strictly in the order of their arrival time.
2.  **SJF (Shortest Job First):** Non-preemptive. The process with the smallest total burst time is selected next.
3.  **SRTF (Shortest Remaining Time First):** Preemptive version of SJF. The CPU switches to a new process if its remaining time is lower than the current running process.
4.  **RR (Round Robin):** Preemptive. Each process is given a fixed time slice (quantum). If it doesn't finish, it moves to the back of the queue.
5.  **PRIO_NP (Priority Non-Preemptive):** The process with the highest priority (lowest integer value) runs next but cannot be stopped once started.
6.  **PRIO_P (Priority Preemptive):** The CPU immediately switches if a higher priority process arrives.

## Discussion of Results

Based on the simulation runs using `processes.txt`, here are the key observations:

1.  **Waiting Time vs. Fairness:**

    - **SRTF** consistently achieved the lowest Average Waiting Time (6.50). This is expected as it greedily finishes short tasks first.
    - **FCFS** had a higher waiting time (8.75) and can suffer from the "Convoy Effect" if long processes arrive first.

2.  **Response Time Trade-off (FCFS vs. RR):**

    - **Round Robin (RR)** had a higher Average Waiting Time (11.75) compared to FCFS.
    - _However_, RR provided much better **Response Time** (4.50 vs 8.75). This proves RR is superior for interactive systems where responsiveness matters more than raw throughput.

3.  **Context Switches:**
    - **FCFS** and **SJF** had minimal context switches.
    - **RR** and **SRTF** had higher context switches due to preemption. This improves fairness but introduces CPU overhead in real systems.

**A precaution for the implementation =>** I had to create two empty files in each folder of "algorithms" and "utils to avoid catching an error while reading the packages especially in old versions of Python and the name of them is (**/ _init_ /.py**)

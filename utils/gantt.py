def print_ascii_gantt(gantt_data):
    """
    Generates a readable ASCII Gantt chart showing process execution intervals.
    gantt_data is a list of tuples: (pid, start_time, end_time)
    """
    if not gantt_data:
        print("No Gantt data available.")
        return

    print("\n--- ASCII Gantt Chart ---")
    
    # 1. Top Border
    # Each segment length is based on the duration (end - start) for visual scaling
    top_line = " "
    for pid, start, end in gantt_data:
        width = max(len(pid) + 2, (end - start) * 2)
        top_line += "_" * width + " "
    print(top_line)

    # 2. Process ID Line
    id_line = "|"
    for pid, start, end in gantt_data:
        width = max(len(pid) + 2, (end - start) * 2)
        id_line += f"{pid:^{width}}|"
    print(id_line)

    # 3. Bottom Border
    bottom_line = "|"
    for pid, start, end in gantt_data:
        width = max(len(pid) + 2, (end - start) * 2)
        bottom_line += "_" * width + "|"
    print(bottom_line)

    # 4. Time Markers
    time_line = "0"
    for pid, start, end in gantt_data:
        width = max(len(pid) + 2, (end - start) * 2)
        time_line += f"{end:>{width + 1}}"
    print(time_line)
    print("\n")
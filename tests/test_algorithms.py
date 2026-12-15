"""Unit tests for the CPU Process Scheduling algorithms.

Golden values in this file were independently verified by running the
simulator against ``processes.txt`` (P1: 0/8/2, P2: 1/4/1, P3: 2/9/3, P4: 3/5/2).
"""
import os
import sys

import pytest

# Make project root importable regardless of the CWD pytest runs from.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from utils.parser import Process, parse_input  # noqa: E402
from utils.statistics import calculate_averages  # noqa: E402
from algorithms.fcfs import run_fcfs  # noqa: E402
from algorithms.sjf import run_sjf  # noqa: E402
from algorithms.srtf import run_srtf  # noqa: E402
from algorithms.rr import run_rr  # noqa: E402
from algorithms.priority_np import run_priority_np  # noqa: E402
from algorithms.priority_p import run_priority_p  # noqa: E402

PROCESSES_FILE = os.path.join(PROJECT_ROOT, "processes.txt")


def make_processes():
    """Return a fresh, deep-copied set of the 4 standard processes."""
    procs = parse_input(PROCESSES_FILE)
    return [Process(p.pid, p.arrival_time, p.burst_time, p.priority) for p in procs]


def expected_averages():
    """The verified golden averages for the standard 4-process workload."""
    return {
        "FCFS":   (15.25, 8.75, 8.75),
        "SJF":    (14.25, 7.75, 7.75),
        "SRTF":   (13.00, 6.50, 4.25),
        "RR4":    (18.25, 11.75, 4.50),   # Round Robin, quantum = 4
        "PRIO_NP": (14.25, 7.75, 7.75),
        "PRIO_P": (13.50, 7.00, 6.00),
    }


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------

def test_parse_input_ignores_comments_and_blank_lines():
    procs = parse_input(PROCESSES_FILE)
    assert len(procs) == 4


def test_parse_input_fields():
    first = parse_input(PROCESSES_FILE)[0]
    assert first.pid == "P1"
    assert first.arrival_time == 0
    assert first.burst_time == 8
    assert first.priority == 2


# ---------------------------------------------------------------------------
# FCFS
# ---------------------------------------------------------------------------

def test_fcfs_per_process_metrics():
    results, gantt, _ = run_fcfs(make_processes())
    by_pid = {p.pid: p for p in results}

    assert by_pid["P1"].completion_time == 8
    assert by_pid["P1"].turnaround_time == 8
    assert by_pid["P1"].waiting_time == 0
    assert by_pid["P1"].response_time == 0

    assert by_pid["P2"].completion_time == 12
    assert by_pid["P2"].turnaround_time == 11
    assert by_pid["P2"].waiting_time == 7

    assert by_pid["P4"].completion_time == 26
    assert by_pid["P4"].turnaround_time == 23
    assert by_pid["P4"].waiting_time == 18


def test_fcfs_execution_order():
    _, gantt, _ = run_fcfs(make_processes())
    order = [g[0] for g in gantt]
    assert order == ["P1", "P2", "P3", "P4"]


def test_fcfs_averages():
    results, _, _ = run_fcfs(make_processes())
    assert calculate_averages(results) == pytest.approx(expected_averages()["FCFS"])


# ---------------------------------------------------------------------------
# SJF
# ---------------------------------------------------------------------------

def test_sjf_averages():
    results, _, _ = run_sjf(make_processes())
    assert calculate_averages(results) == pytest.approx(expected_averages()["SJF"])


def test_sjf_picks_shortest_burst_first():
    # At t=0 only P1 (burst 8) is available, so it runs first; P2 (burst 4) runs next.
    _, gantt, _ = run_sjf(make_processes())
    assert gantt[0][0] == "P1"
    assert gantt[1][0] == "P2"


# ---------------------------------------------------------------------------
# SRTF
# ---------------------------------------------------------------------------

def test_srtf_averages():
    results, _, _ = run_srtf(make_processes())
    assert calculate_averages(results) == pytest.approx(expected_averages()["SRTF"])


def test_srtf_has_no_stats_errors():
    # Verify no process is left un-Completed with bogus timestamps.
    results, _, _ = run_srtf(make_processes())
    for p in results:
        assert p.completion_time >= p.arrival_time
        assert p.turnaround_time >= 0
        assert p.waiting_time >= 0


# ---------------------------------------------------------------------------
# Round Robin
# ---------------------------------------------------------------------------

def test_rr_averages_quantum4():
    results, _, _ = run_rr(make_processes(), quantum=4)
    assert calculate_averages(results) == pytest.approx(expected_averages()["RR4"])


def test_rr_averages_quantum2():
    # Independently verified: with quantum=2, avg waiting = 12.75, response = 2.0.
    results, _, _ = run_rr(make_processes(), quantum=2)
    avg_t, avg_w, avg_r = calculate_averages(results)
    assert avg_w == pytest.approx(12.75)
    assert avg_r == pytest.approx(2.0)


def test_rr_requires_positive_quantum():
    # All processes complete regardless of quantum; verify no infinite loop.
    results, _, _ = run_rr(make_processes(), quantum=1)
    assert all(p.completion_time > 0 for p in results)


# ---------------------------------------------------------------------------
# Priority (Non-Preemptive)
# ---------------------------------------------------------------------------

def test_priority_np_averages():
    results, _, _ = run_priority_np(make_processes())
    assert calculate_averages(results) == pytest.approx(expected_averages()["PRIO_NP"])


def test_priority_np_highest_priority_runs_first():
    # P2 has priority 1 (lowest value = highest priority) and arrives at t=1.
    _, gantt, _ = run_priority_np(make_processes())
    # P1 runs first (only available at t=0), then P2 must run before P3/P4.
    non_first = [g[0] for g in gantt[1:]]
    assert non_first[0] == "P2"


# ---------------------------------------------------------------------------
# Priority (Preemptive)
# ---------------------------------------------------------------------------

def test_priority_p_averages():
    results, _, _ = run_priority_p(make_processes())
    assert calculate_averages(results) == pytest.approx(expected_averages()["PRIO_P"])


# ---------------------------------------------------------------------------
# Cross-algorithm invariants
# ---------------------------------------------------------------------------

def test_all_algorithms_complete_all_processes():
    for make_run in (run_fcfs, run_sjf, run_srtf, run_priority_np, run_priority_p):
        results, _, _ = make_run(make_processes())
        assert len(results) == 4
        for p in results:
            assert p.completion_time > 0


def test_gantt_times_are_contiguous():
    _, gantt, _ = run_fcfs(make_processes())
    prev_end = 0
    for pid, start, end in gantt:
        assert start == prev_end
        assert end > start
        prev_end = end
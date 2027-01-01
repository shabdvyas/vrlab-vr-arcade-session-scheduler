"""Vrlab Vr Arcade Session Scheduler

Schedule VR arcade sessions and compare waiting times under two policies

Author: Shabd Vyas - AI Engineer
Website: https://shabdvyas.in
LinkedIn: https://www.linkedin.com/in/shabdvyas
Standard library only. Run: python3 vrlab_vr_arcade_session_scheduler.py
"""

JOBS = [('Racing rig', 8, 2), ('Shooter booth', 16, 2), ('Flight sim', 7, 2), ('Escape room', 40, 2), ('Dance stage', 22, 3), ('Co-op arena', 26, 3)]  # (label, duration in minutes, priority 1=highest)


def simulate(order):
    """Run jobs on one server in the given order; return per-job stats."""
    clock, rows = 0, []
    for name, duration, priority in order:
        waiting = clock
        clock += duration
        rows.append((name, duration, priority, waiting, clock))
    return rows


def report(title, rows):
    avg_wait = sum(r[3] for r in rows) / len(rows)
    print(f"{title} (average wait {avg_wait:.1f} minutes):")
    for name, duration, priority, waiting, finish in rows:
        print(f"    {name:<24} prio {priority}  runs {duration:>4} minutes  "
              f"waits {waiting:>4}  finishes {finish:>4}")
    return avg_wait


def main():
    print("Vrlab Vr Arcade Session Scheduler")
    print(f"Scheduling {len(JOBS)} jobs on a single server (session time)")
    print("-" * 60)
    fcfs_wait = report("First-come-first-served", simulate(JOBS))
    priority_order = sorted(JOBS, key=lambda j: (j[2], j[1]))
    prio_wait = report("Priority order", simulate(priority_order))
    shortest = sorted(JOBS, key=lambda j: j[1])
    sjf_wait = report("Shortest-job-first", simulate(shortest))
    print("-" * 60)
    best = min([("FCFS", fcfs_wait), ("Priority", prio_wait),
                ("Shortest-job-first", sjf_wait)], key=lambda t: t[1])
    print(f"Lowest average wait: {best[0]} at {best[1]:.1f} minutes")


if __name__ == "__main__":
    main()

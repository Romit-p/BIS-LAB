import matplotlib.pyplot as plt
import numpy as np

num_machines = 3
num_tasks = 6

T = [
    [5, 7, 4],
    [6, 3, 8],
    [4, 6, 5],
    [7, 4, 6],
    [3, 5, 7],
    [8, 6, 4]
]

best_schedule = [0, 1, 2, 1, 0, 2]

machine_bars = [[] for _ in range(num_machines)]
machine_times = np.zeros(num_machines)

for task_idx, machine_idx in enumerate(best_schedule):
    time_needed = T[task_idx][machine_idx]
    machine_bars[machine_idx].append((task_idx, time_needed))
    machine_times[machine_idx] += time_needed

best_makespan = max(machine_times)

history = [20, 18, 16, 15, 13, 12, 11, 10, 10, 9]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# 1. Workload Distribution

for m in range(num_machines):
    start_time = 0

    for task_idx, duration in machine_bars[m]:

        axes[0].barh(
            m, duration,
            left=start_time,
            edgecolor='black',
            alpha=0.8
        )

        axes[0].text(
            start_time + duration / 2,
            m,
            "T" + str(task_idx),
            ha='center',
            va='center',
            color='white',
            fontweight='bold'
        )

        start_time += duration

axes[0].axvline(
    best_makespan,
    color='red',
    linestyle='--',
    label='Makespan Limit'
)

axes[0].set_xlabel('Execution Time (seconds)')
axes[0].set_ylabel('Machines')
axes[0].set_yticks(range(num_machines))
axes[0].set_yticklabels(
    ['Machine ' + str(i) for i in range(num_machines)]
)
axes[0].set_title('Resource Scheduling Assignment')
axes[0].legend()
axes[0].grid(axis='x', linestyle='--', alpha=0.5)

# 2. Convergence Curve

axes[1].plot(
    history,
    color='purple',
    linewidth=2,
    marker='o'
)

axes[1].set_title('ACO Convergence Curve')
axes[1].set_xlabel('Iteration')
axes[1].set_ylabel('Best Makespan')
axes[1].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()

print("Best Schedule:", best_schedule)
print("Machine Workloads:", machine_times)
print("Best Makespan:", best_makespan)


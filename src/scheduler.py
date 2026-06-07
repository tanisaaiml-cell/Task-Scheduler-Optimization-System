import heapq
from typing import List, Tuple
from .task import Task


def sort_by_deadline_priority(tasks: List[Task]) -> List[Task]:
    """Sort tasks by earliest deadline, then higher priority, then higher profit."""
    return sorted(tasks, key=lambda t: (t.deadline, -t.priority, -t.profit, t.execution_time))


def priority_queue_view(tasks: List[Task]) -> list[tuple[int, int, int, str]]:
    """Return the heap ordering used by the scheduler for explanation/debugging."""
    heap = []
    for task in tasks:
        heapq.heappush(heap, (-task.priority, -task.profit, task.deadline, task.task_name))
    ordered = []
    while heap:
        ordered.append(heapq.heappop(heap))
    return ordered


def greedy_schedule(tasks: List[Task]) -> Tuple[list[dict], list[Task], dict]:
    """
    Greedy scheduling algorithm with heap optimization.

    Strategy used here:
    1. Sort tasks by earliest deadline.
    2. Keep selected tasks in a min-heap based on weighted value.
    3. Add each task and increase total execution time.
    4. If total execution time exceeds the current deadline, remove the lowest-value task.
    5. The remaining tasks form a high-value feasible schedule.

    Weighted value = priority * 100 + profit
    This gives priority more importance, while still considering profit/score.
    """
    sorted_tasks = sort_by_deadline_priority(tasks)
    selected_heap: list[tuple[int, int, Task]] = []
    total_time = 0
    counter = 0

    for task in sorted_tasks:
        weighted_value = task.priority * 100 + task.profit
        heapq.heappush(selected_heap, (weighted_value, counter, task))
        total_time += task.execution_time
        counter += 1

        if total_time > task.deadline:
            _, _, removed_task = heapq.heappop(selected_heap)
            total_time -= removed_task.execution_time

    selected_tasks = [item[2] for item in selected_heap]
    selected_names = {task.task_name for task in selected_tasks}

    # Execute selected tasks by earliest deadline; if tie, higher priority/profit first.
    execution_order = sort_by_deadline_priority(selected_tasks)
    schedule: list[dict] = []
    current_time = 0
    for order, task in enumerate(execution_order, start=1):
        start = current_time
        end = current_time + task.execution_time
        schedule.append({
            "order": order,
            "task_name": task.task_name,
            "priority": task.priority,
            "deadline": task.deadline,
            "execution_time": task.execution_time,
            "profit": task.profit,
            "start_time": start,
            "end_time": end,
            "status": "Completed" if end <= task.deadline else "Late",
        })
        current_time = end

    missed = [task for task in tasks if task.task_name not in selected_names]
    total_profit = sum(row["profit"] for row in schedule if row["status"] == "Completed")
    total_execution_time = sum(row["execution_time"] for row in schedule)
    max_deadline = max((task.deadline for task in tasks), default=0)
    completed_count = sum(1 for row in schedule if row["status"] == "Completed")
    completion_rate = (completed_count / len(tasks) * 100) if tasks else 0

    metrics = {
        "total_tasks": len(tasks),
        "completed_tasks": completed_count,
        "missed_tasks": len(missed),
        "total_profit": total_profit,
        "total_execution_time": total_execution_time,
        "max_deadline": max_deadline,
        "completion_rate": round(completion_rate, 2),
    }
    return schedule, missed, metrics

def generate_report(schedule: list[dict], missed: List[Task], metrics: dict) -> str:
    """Create a human-readable schedule report."""
    lines = []
    lines.append("TASK SCHEDULER OPTIMIZATION SYSTEM - PERFORMANCE REPORT")
    lines.append("=" * 65)
    lines.append(f"Total Tasks       : {metrics['total_tasks']}")
    lines.append(f"Completed Tasks   : {metrics['completed_tasks']}")
    lines.append(f"Missed Tasks      : {metrics['missed_tasks']}")
    lines.append(f"Completion Rate   : {metrics['completion_rate']}%")
    lines.append(f"Total Profit/Score: {metrics['total_profit']}")
    lines.append(f"Execution Time    : {metrics['total_execution_time']} time units")
    lines.append("")
    lines.append("OPTIMIZED EXECUTION TIMELINE")
    lines.append("-" * 65)
    for row in schedule:
        lines.append(
            f"{row['order']:02d}. {row['task_name']} | "
            f"Start: {row['start_time']} | End: {row['end_time']} | "
            f"Deadline: {row['deadline']} | Priority: {row['priority']} | Score: {row['profit']}"
        )
    lines.append("")
    lines.append("MISSED TASKS")
    lines.append("-" * 65)
    if missed:
        for task in missed:
            lines.append(
                f"- {task.task_name} | Deadline: {task.deadline} | "
                f"Execution: {task.execution_time} | Priority: {task.priority} | Score: {task.profit}"
            )
    else:
        lines.append("No missed tasks. Excellent schedule!")
    return "\n".join(lines)

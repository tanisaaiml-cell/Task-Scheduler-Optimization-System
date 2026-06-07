from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from src.io_utils import read_tasks_from_csv, write_schedule_csv, write_text_report
from src.scheduler import sort_by_deadline_priority, priority_queue_view, greedy_schedule, generate_report
from src.visualizer import save_timeline_chart, save_summary_chart

console = Console()
BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "sample_tasks.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def show_tasks_table(title: str, tasks):
    table = Table(title=title, style="bold magenta", header_style="bold cyan")
    table.add_column("Task")
    table.add_column("Priority", justify="center")
    table.add_column("Deadline", justify="center")
    table.add_column("Execution", justify="center")
    table.add_column("Score", justify="center")
    for t in tasks:
        table.add_row(t.task_name, str(t.priority), str(t.deadline), str(t.execution_time), str(t.profit))
    console.print(table)


def show_schedule(schedule):
    table = Table(title="Optimized Schedule", style="bold green", header_style="bold yellow")
    for col in ["Order", "Task", "Start", "End", "Deadline", "Priority", "Score", "Status"]:
        table.add_column(col, justify="center")
    for row in schedule:
        table.add_row(
            str(row["order"]), row["task_name"], str(row["start_time"]), str(row["end_time"]),
            str(row["deadline"]), str(row["priority"]), str(row["profit"]), row["status"]
        )
    console.print(table)


def main():
    console.print(Panel.fit("[bold cyan]Task Scheduler Optimization System[/bold cyan]\n[green]DSA Project using Sorting + Heap + Greedy Algorithm[/green]", border_style="magenta"))
    tasks = read_tasks_from_csv(DATA_PATH)
    show_tasks_table("Input Tasks", tasks)

    sorted_tasks = sort_by_deadline_priority(tasks)
    show_tasks_table("Tasks Sorted by Deadline + Priority", sorted_tasks)

    console.print("\n[bold cyan]Priority Queue View: (-priority, -profit, deadline, task)[/bold cyan]")
    for item in priority_queue_view(tasks):
        console.print(item)

    schedule, missed, metrics = greedy_schedule(tasks)
    show_schedule(schedule)

    if missed:
        show_tasks_table("Missed Deadline Tasks", missed)
    else:
        console.print("[bold green]No missed tasks![/bold green]")

    report = generate_report(schedule, missed, metrics)
    write_schedule_csv(schedule, OUTPUT_DIR / "optimized_schedule.csv")
    write_text_report(report, OUTPUT_DIR / "schedule_report.txt")
    save_timeline_chart(schedule, OUTPUT_DIR / "timeline_chart.png")
    save_summary_chart(metrics, OUTPUT_DIR / "summary_chart.png")

    console.print(Panel(report, title="Performance Report", border_style="cyan"))
    console.print("\n[bold green]Files generated in outputs/:[/bold green]")
    console.print("- optimized_schedule.csv")
    console.print("- schedule_report.txt")
    console.print("- timeline_chart.png")
    console.print("- summary_chart.png")


if __name__ == "__main__":
    main()

import csv
from pathlib import Path
from typing import List
from .task import Task


def read_tasks_from_csv(path: str | Path) -> List[Task]:
    """Read tasks from a CSV file and validate each row."""
    tasks: List[Task] = []
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"task_name", "priority", "deadline", "execution_time", "profit"}
        if not required.issubset(set(reader.fieldnames or [])):
            raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")

        for row in reader:
            task = Task(
                task_name=row["task_name"],
                priority=int(row["priority"]),
                deadline=int(row["deadline"]),
                execution_time=int(row["execution_time"]),
                profit=int(row["profit"]),
            )
            task.validate()
            tasks.append(task)
    return tasks


def write_schedule_csv(schedule: list[dict], path: str | Path) -> None:
    """Save scheduled tasks to CSV."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["order", "task_name", "priority", "deadline", "execution_time", "profit", "start_time", "end_time", "status"]
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(schedule)


def write_text_report(report: str, path: str | Path) -> None:
    """Save the final report as a text file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")

from dataclasses import dataclass

@dataclass(order=True)
class Task:
    """Represents one task in the scheduler."""
    task_name: str
    priority: int
    deadline: int
    execution_time: int
    profit: int

    def validate(self) -> None:
        if not self.task_name.strip():
            raise ValueError("Task name cannot be empty")
        if not 1 <= self.priority <= 5:
            raise ValueError(f"Priority must be between 1 and 5 for {self.task_name}")
        if self.deadline <= 0:
            raise ValueError(f"Deadline must be positive for {self.task_name}")
        if self.execution_time <= 0:
            raise ValueError(f"Execution time must be positive for {self.task_name}")
        if self.profit < 0:
            raise ValueError(f"Profit cannot be negative for {self.task_name}")

from pathlib import Path
import matplotlib.pyplot as plt


def save_timeline_chart(schedule: list[dict], path: str | Path) -> None:
    """Create a Gantt-style execution timeline chart."""
    if not schedule:
        return
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(11, 6))
    fig.patch.set_facecolor("#050505")
    ax.set_facecolor("#111111")

    labels = []
    for i, row in enumerate(schedule):
        ax.barh(i, row["execution_time"], left=row["start_time"], edgecolor="white")
        labels.append(row["task_name"])
        ax.text(row["start_time"] + row["execution_time"] / 2, i, f"P{row['priority']} | {row['profit']}",
                ha="center", va="center", color="white", fontsize=9)

    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, color="white")
    ax.set_xlabel("Time Units", color="white")
    ax.set_title("Optimized Task Execution Timeline", color="white", fontsize=15, weight="bold")
    ax.tick_params(colors="white")
    ax.grid(axis="x", alpha=0.25)
    for spine in ax.spines.values():
        spine.set_color("white")
    plt.tight_layout()
    plt.savefig(path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)


def save_summary_chart(metrics: dict, path: str | Path) -> None:
    """Create a completed vs missed summary chart."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 5))
    fig.patch.set_facecolor("#050505")
    ax.set_facecolor("#111111")
    categories = ["Completed", "Missed"]
    values = [metrics["completed_tasks"], metrics["missed_tasks"]]
    ax.bar(categories, values, edgecolor="white")
    ax.set_title("Task Completion Performance", color="white", fontsize=15, weight="bold")
    ax.set_ylabel("Number of Tasks", color="white")
    ax.tick_params(colors="white")
    ax.grid(axis="y", alpha=0.25)
    for spine in ax.spines.values():
        spine.set_color("white")
    for i, value in enumerate(values):
        ax.text(i, value + 0.05, str(value), ha="center", color="white", weight="bold")
    plt.tight_layout()
    plt.savefig(path, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)

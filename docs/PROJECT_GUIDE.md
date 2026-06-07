# Project Guide: Task Scheduler Optimization System

## Full Workflow

```text
Task Input → Task Validation → Deadline/Priority Sorting → Heap Optimization → Optimized Schedule → Timeline → Performance Report
```

## What to Capture for Screenshots

1. Project folder screenshot
2. `data/sample_tasks.csv` screenshot
3. Terminal after `python main.py`
4. Sorted task list output
5. Priority queue output
6. Optimized schedule table
7. Missed task table
8. `outputs/schedule_report.txt`
9. `outputs/timeline_chart.png`
10. Streamlit dashboard after `streamlit run app.py`
11. GitHub repository preview

## GitHub Proof Plan

### Day 1
- Create folder structure
- Add sample CSV
- Commit: `Add project setup and sample task dataset`

### Day 2
- Add Task class
- Add validation
- Commit: `Implement task model and validation`

### Day 3
- Add sorting logic
- Commit: `Add task sorting by deadline and priority`

### Day 4
- Add heap and greedy scheduling
- Commit: `Implement heap based greedy scheduler`

### Day 5
- Add report generation and visualization
- Commit: `Generate reports and task timeline charts`

### Day 6
- Add Streamlit dark dashboard and README
- Commit: `Add dark dashboard and project documentation`

## Beginner Mistakes to Avoid

- Do not rename CSV columns.
- Do not delete `src/__init__.py`.
- Do not upload `.venv` to GitHub.
- Always run commands from the project root folder.
- If Streamlit command is not recognized, run `pip install streamlit` again inside the virtual environment.

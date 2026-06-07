# ⚡ Task Scheduler Optimization System

A complete DSA course project that optimizes task execution order using **Sorting, Priority Queue / Heap, Greedy Algorithm, Queue-style execution timeline, and performance reporting**.

This project is designed as a GitHub proof-of-work project for students targeting Software Developer, DSA, Backend Developer, System Design, and Coding Interview roles.

---

## 1. Project Explanation

### Simple Explanation
A Task Scheduler Optimization System decides **which task should be done first** so that important tasks are completed before their deadlines. Each task has a priority, deadline, execution time, and profit/importance score.

Example: If you have assignments, coding tasks, testing, documentation, and deployment, this system helps decide the best execution order.

### Technical Explanation
The system models tasks as structured objects and applies a scheduling strategy:

`task input → priority/deadline sorting → heap-based scheduling → optimized task order → execution timeline → performance report`

The algorithm sorts tasks by deadline, uses a priority queue to select high-priority/high-profit tasks, checks deadline feasibility, and produces completed/missed task reports.

### Problem It Solves
Without optimization, tasks may be completed randomly, causing important deadlines to be missed. This project improves task planning by maximizing completed high-value tasks and total score/profit.

### Why Scheduling Optimization Is Important
Scheduling is used in many real-world systems:

- **Operating Systems:** CPU scheduling decides which process runs next.
- **Companies:** Teams prioritize tasks based on deadline and business value.
- **Project Management Tools:** Jira, Trello, Asana, and Notion use priority/deadline logic.
- **Cloud Systems:** Servers schedule jobs and workloads efficiently.
- **CPU Schedulers:** Algorithms like priority scheduling, shortest job first, and round robin use similar concepts.

### DSA Concepts Demonstrated
- Classes and objects
- Sorting
- Priority Queue / Heap
- Greedy algorithm
- Queue-style execution timeline
- File handling
- CSV report generation
- Time complexity analysis

---

## 2. Tech Stack Options

### Option A: Easy
- Python
- Sorting
- Lists
- CSV file handling
- CLI interface

Best for absolute beginners.

### Option B: Intermediate ✅ Selected
- Python
- Priority Queue / Heap using `heapq`
- Greedy scheduling algorithm
- Streamlit dark UI dashboard
- Matplotlib visualizations
- CSV and text reports
- CLI + web dashboard

Best for students because it is beginner-friendly but still looks strong on GitHub.

### Option C: Advanced
- C++ or Python
- Multiple scheduling algorithms
- Dynamic programming comparison
- Database integration
- Full-stack dashboard
- Authentication and deployment

Best for advanced portfolio projects.

---

## 3. Project Architecture

### Input
Each task contains:

- task name
- priority
- deadline
- execution time
- profit / importance score

### Processing
- Validate task data
- Sort tasks by deadline and priority
- Insert tasks into priority queue / heap
- Select best task greedily
- Generate optimized execution order
- Detect missed deadlines
- Calculate total score/profit

### Output
- Optimized task schedule
- Execution timeline
- Missed tasks
- Total score/profit
- Performance report
- Visualization charts

### Text Architecture Diagram

```text
+--------------------+
| Task Input CSV/UI  |
+---------+----------+
          |
          v
+--------------------+
| Validate Task Data |
+---------+----------+
          |
          v
+-----------------------------+
| Sort by Deadline + Priority |
+---------+-------------------+
          |
          v
+-----------------------------+
| Priority Queue / Max Heap   |
+---------+-------------------+
          |
          v
+-----------------------------+
| Greedy Scheduling Algorithm |
+---------+-------------------+
          |
          v
+-----------------------------+
| Timeline + Performance Calc |
+---------+-------------------+
          |
          v
+-----------------------------+
| Reports + Charts + UI       |
+-----------------------------+
```

### Algorithm Flow

```text
Start
  ↓
Read tasks
  ↓
Validate priority, deadline, execution time, profit
  ↓
Sort tasks by earliest deadline
  ↓
Push available tasks into heap
  ↓
Pick highest priority and highest profit task
  ↓
Check if task can finish before deadline
  ↓
If yes: add to schedule
If no: mark as missed
  ↓
Calculate total profit, completion rate, missed tasks
  ↓
Generate report and charts
End
```

### Data Structure Explanation

| Data Structure | Usage |
|---|---|
| List | Stores all tasks |
| Class / Dataclass | Represents each task cleanly |
| Sorting | Orders tasks by deadline and priority |
| Heap / Priority Queue | Selects the most important task efficiently |
| Dictionary | Stores schedule rows and metrics |
| CSV/Text File | Saves output reports |

---

## 4. Implementation Plan

### Phase 1: Setup
**What:** Create folders, install Python libraries.  
**Why:** Keeps project organized.  
**Expected Output:** Working environment.  
**Beginner Mistakes:** Installing packages globally without virtual environment.

### Phase 2: Task Input Creation
**What:** Create `data/sample_tasks.csv`.  
**Why:** Provides test data.  
**Expected Output:** Task dataset.  
**Beginner Mistakes:** Wrong column names.

### Phase 3: Task Validation
**What:** Check priority, deadline, execution time, profit.  
**Why:** Prevents invalid scheduling.  
**Expected Output:** Clean tasks.  
**Beginner Mistakes:** Accepting negative time or empty task names.

### Phase 4: Sorting by Deadline/Priority
**What:** Sort tasks using deadline, priority, profit.  
**Why:** Deadlines guide scheduling order.  
**Expected Output:** Sorted task list.  
**Beginner Mistakes:** Sorting only by priority and ignoring deadlines.

### Phase 5: Priority Queue Implementation
**What:** Use Python `heapq`.  
**Why:** Efficiently picks best task.  
**Expected Output:** Heap ordering.  
**Beginner Mistakes:** Forgetting Python heap is min-heap.

### Phase 6: Scheduling Algorithm
**What:** Apply greedy scheduling.  
**Why:** Builds optimized order.  
**Expected Output:** Completed and missed tasks.  
**Beginner Mistakes:** Not checking if task end time exceeds deadline.

### Phase 7: Execution Timeline Generation
**What:** Track start and end time.  
**Why:** Shows virtual execution.  
**Expected Output:** Gantt-style timeline.  
**Beginner Mistakes:** Updating time incorrectly.

### Phase 8: Performance Calculation
**What:** Calculate total score, completion rate, missed tasks.  
**Why:** Makes the project measurable.  
**Expected Output:** Metrics.  
**Beginner Mistakes:** Counting missed tasks incorrectly.

### Phase 9: Report Generation
**What:** Export CSV, text report, charts.  
**Why:** Creates GitHub proof.  
**Expected Output:** Files in `outputs/`.  
**Beginner Mistakes:** Not creating output folders before writing files.

### Phase 10: GitHub Upload
**What:** Push code, screenshots, README.  
**Why:** Builds proof-of-work.  
**Expected Output:** Professional GitHub repository.  
**Beginner Mistakes:** Uploading `.venv` or cache files.

---

## 5. Folder Structure

```text
Task-Scheduler-Optimization-System/
│
├── data/                  # Sample task dataset
├── src/                   # Core Python modules
├── outputs/               # Generated reports and charts
├── images/                # Screenshots for README
├── docs/                  # Notes, interview prep, GitHub plan
├── .streamlit/            # Dark theme configuration
├── README.md              # Full documentation
├── requirements.txt       # Required Python libraries
├── .gitignore             # Files ignored by Git
├── app.py                 # Streamlit dark dashboard
└── main.py                # CLI runner
```

---

## 6. Installation Guide

### Python Setup
Recommended Python version: **Python 3.11**

Check version:

```bash
python --version
```

Create virtual environment:

Windows CMD:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Mac/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 7. How to Run Project

### Run CLI Version

```bash
python main.py
```

### Run Dark UI Dashboard

```bash
streamlit run app.py
```

Then open the local URL shown in terminal.

---

## 8. Sample Input

```csv
task_name,priority,deadline,execution_time,profit
Design UI,4,5,2,80
Write Backend API,5,4,2,100
Database Schema,3,3,1,65
Testing,4,7,2,75
Deployment,5,8,1,90
```

---

## 9. Expected Output

The program generates:

```text
Total Tasks       : 10
Completed Tasks   : 7
Missed Tasks      : 3
Completion Rate   : 70.0%
Total Profit/Score: 550
```

Output files:

```text
outputs/optimized_schedule.csv
outputs/schedule_report.txt
outputs/timeline_chart.png
outputs/summary_chart.png
```

---

## 10. Virtual Simulation

To simulate scheduling:

1. Open `data/sample_tasks.csv`.
2. Add tasks with priority, deadline, execution time, and profit.
3. Run `python main.py`.
4. Check optimized order in terminal.
5. Open `outputs/schedule_report.txt`.
6. Open `outputs/timeline_chart.png` and `outputs/summary_chart.png`.
7. Run `streamlit run app.py` for dashboard visualization.

### Screenshots to Capture
- Project folder screenshot
- CSV input dataset screenshot
- CLI sorted task output
- Priority queue output
- Optimized schedule output
- Missed deadline output
- Total score/profit output
- Streamlit dashboard screenshot
- Timeline chart screenshot
- GitHub repository preview

---

## 11. GitHub Upload Steps

### Best Repository Name
`Task-Scheduler-Optimization-System`

### Description
`DSA-based task scheduler using sorting, heap priority queue, greedy optimization, dark UI dashboard, and performance reports.`

### GitHub Tags
`python` `dsa` `greedy-algorithm` `priority-queue` `heap` `scheduling-algorithm` `streamlit` `matplotlib` `portfolio-project`

### Commands

```bash
git init
git add .
git commit -m "Initial commit: add task scheduler optimization project"
git branch -M main
git remote add origin https://github.com/your-username/Task-Scheduler-Optimization-System.git
git push -u origin main
```

---

## 12. Proof Building Strategy

### Day 1: Setup and Task Input
Commit:

```bash
git commit -m "Add project setup and sample task dataset"
```

Screenshot:
- Folder structure
- CSV dataset

### Day 2: Sorting Logic
Commit:

```bash
git commit -m "Implement task sorting by deadline and priority"
```

Screenshot:
- Sorted task output

### Day 3: Priority Queue Implementation
Commit:

```bash
git commit -m "Add heap based priority queue logic"
```

Screenshot:
- Priority queue output

### Day 4: Scheduling Algorithm
Commit:

```bash
git commit -m "Implement greedy scheduling algorithm"
```

Screenshot:
- Optimized schedule

### Day 5: Performance Report
Commit:

```bash
git commit -m "Generate performance reports and charts"
```

Screenshot:
- Report and visualizations

### Day 6: GitHub Documentation
Commit:

```bash
git commit -m "Add complete README and interview preparation docs"
```

Screenshot:
- GitHub repo preview

---

## 13. Interview Preparation

### Q1. Explain your project.
**Answer:** My project is a Task Scheduler Optimization System. It takes tasks as input with priority, deadline, execution time, and profit score. Then it validates the tasks, sorts them by deadline, uses a priority queue to choose high-priority and high-profit tasks, and applies a greedy algorithm to create an optimized execution order. It also detects missed deadlines, calculates total score, and generates reports and visualizations.

### Q2. Which DSA concepts did you use?
**Answer:** I used sorting, heap/priority queue, greedy algorithm, lists, dictionaries, classes, and file handling.

### Q3. Why did you use a heap?
**Answer:** A heap helps select the highest priority task efficiently. In Python, `heapq` is a min-heap, so I stored negative priority and negative profit values to simulate a max-heap.

### Q4. What is the greedy approach in your project?
**Answer:** At each step, the algorithm picks the best currently available task based on priority and profit, while also checking whether it can finish before its deadline.

### Q5. What is the time complexity?
**Answer:** Sorting takes `O(n log n)`. Heap insert and pop operations take `O(log n)` each. Overall complexity is approximately `O(n log n)`.

### Q6. How does your project relate to operating systems?
**Answer:** Operating systems use CPU scheduling algorithms to decide which process should run next. My project follows a similar idea by selecting tasks based on priority, deadline, and execution time.

### Q7. How do you detect missed tasks?
**Answer:** After scheduling, any task that is not included in the completed schedule is marked as missed.

### Q8. Why is scheduling optimization useful in companies?
**Answer:** Companies have limited time and resources. Scheduling optimization helps teams complete high-impact work before deadlines.

### Q9. How can this project be improved?
**Answer:** It can be improved by adding multiple algorithms like EDF, SJF, Round Robin, DP-based optimization, database support, user login, and deployment.

### Q10. How would you explain this to HR?
**Answer:** I built a project that helps organize tasks smartly. It chooses the most important tasks first, checks deadlines, and gives a clear report. This shows my problem-solving, DSA, Python, documentation, and GitHub skills.

---

## 14. Learning Outcomes

After completing this project, I learned:

- How scheduling algorithms work
- How to use heap/priority queue
- How greedy optimization works
- How to generate reports
- How to build a dark UI dashboard
- How to document a GitHub project professionally
- How to explain a DSA project in interviews

---

## Author

Created by **Tanisa Das** as a DSA proof-of-work project.

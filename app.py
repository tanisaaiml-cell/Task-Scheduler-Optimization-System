from pathlib import Path
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from src.task import Task
from src.scheduler import sort_by_deadline_priority, priority_queue_view, greedy_schedule, generate_report
from src.io_utils import write_schedule_csv, write_text_report
from src.visualizer import save_timeline_chart, save_summary_chart

BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "outputs"

st.set_page_config(
    page_title="Task Scheduler Optimization System",
    page_icon="⚡",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background: radial-gradient(circle at top left, #1d0033 0%, #050505 38%, #000000 100%); color: white; }
.big-title { font-size: 46px; font-weight: 900; background: linear-gradient(90deg,#00F5D4,#9D4EDD,#FF4D6D,#FFD166); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.sub-title { color: #B8B8FF; font-size: 18px; }
.metric-card { padding: 18px; border-radius: 18px; background: linear-gradient(145deg,#141414,#21102f); border: 1px solid #9D4EDD; box-shadow: 0 0 18px rgba(157,78,221,.28); }
.section { padding: 14px; border-radius: 16px; background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.1); }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">⚡ Task Scheduler Optimization System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">A DSA proof-of-work project using Sorting, Heap/Priority Queue, Greedy Scheduling, Timeline Visualization, and Performance Reports.</div>', unsafe_allow_html=True)
st.write("")

sample_data = pd.read_csv(BASE_DIR / "data" / "sample_tasks.csv")

with st.sidebar:
    st.header("🎛️ Control Panel")
    mode = st.radio("Choose input mode", ["Use sample dataset", "Upload CSV", "Create custom tasks"])
    st.caption("CSV columns: task_name, priority, deadline, execution_time, profit")

if mode == "Use sample dataset":
    df = sample_data.copy()
elif mode == "Upload CSV":
    uploaded = st.sidebar.file_uploader("Upload task CSV", type=["csv"])
    df = pd.read_csv(uploaded) if uploaded else sample_data.copy()
else:
    st.sidebar.info("Edit this table and add your own tasks.")
    df = st.data_editor(sample_data.copy(), num_rows="dynamic", use_container_width=True)

st.markdown("### 📥 Input Task Dataset")
st.dataframe(df, use_container_width=True)

try:
    tasks = [Task(str(row.task_name), int(row.priority), int(row.deadline), int(row.execution_time), int(row.profit)) for row in df.itertuples(index=False)]
    for task in tasks:
        task.validate()

    sorted_tasks = sort_by_deadline_priority(tasks)
    schedule, missed, metrics = greedy_schedule(tasks)
    report = generate_report(schedule, missed, metrics)

    col1, col2, col3, col4 = st.columns(4)
    col1.markdown(f'<div class="metric-card"><h4>Total Tasks</h4><h2>{metrics["total_tasks"]}</h2></div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="metric-card"><h4>Completed</h4><h2>{metrics["completed_tasks"]}</h2></div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="metric-card"><h4>Missed</h4><h2>{metrics["missed_tasks"]}</h2></div>', unsafe_allow_html=True)
    col4.markdown(f'<div class="metric-card"><h4>Total Score</h4><h2>{metrics["total_profit"]}</h2></div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["✅ Optimized Schedule", "📊 Visualizations", "🧠 Algorithm View", "❌ Missed Tasks", "📄 Report"])

    with tab1:
        st.markdown("### ✅ Optimized Execution Order")
        st.dataframe(pd.DataFrame(schedule), use_container_width=True)

    with tab2:
        st.markdown("### 🌈 Execution Timeline")
        if schedule:
            fig, ax = plt.subplots(figsize=(12, 6))
            fig.patch.set_facecolor("#050505")
            ax.set_facecolor("#111111")
            labels = []
            for i, row in enumerate(schedule):
                ax.barh(i, row["execution_time"], left=row["start_time"], edgecolor="white")
                labels.append(row["task_name"])
                ax.text(row["start_time"] + row["execution_time"] / 2, i, f"P{row['priority']} | {row['profit']}", ha="center", va="center", color="white")
            ax.set_yticks(range(len(labels)))
            ax.set_yticklabels(labels, color="white")
            ax.set_xlabel("Time Units", color="white")
            ax.set_title("Optimized Task Execution Timeline", color="white", fontsize=16, weight="bold")
            ax.tick_params(colors="white")
            ax.grid(axis="x", alpha=.25)
            for spine in ax.spines.values():
                spine.set_color("white")
            st.pyplot(fig)

        st.markdown("### 📌 Completed vs Missed")
        fig2, ax2 = plt.subplots(figsize=(7, 4))
        fig2.patch.set_facecolor("#050505")
        ax2.set_facecolor("#111111")
        ax2.bar(["Completed", "Missed"], [metrics["completed_tasks"], metrics["missed_tasks"]], edgecolor="white")
        ax2.set_ylabel("Tasks", color="white")
        ax2.set_title("Performance Summary", color="white", fontsize=15, weight="bold")
        ax2.tick_params(colors="white")
        ax2.grid(axis="y", alpha=.25)
        for spine in ax2.spines.values():
            spine.set_color("white")
        st.pyplot(fig2)

    with tab3:
        st.markdown("### 🧠 Sorted Task List")
        st.dataframe(pd.DataFrame([t.__dict__ for t in sorted_tasks]), use_container_width=True)
        st.markdown("### 🧺 Priority Queue / Heap View")
        heap_df = pd.DataFrame(priority_queue_view(tasks), columns=["-Priority", "-Profit", "Deadline", "Task"])
        st.dataframe(heap_df, use_container_width=True)
        st.info("Negative priority/profit values are used because Python heapq is a min-heap. By storing negative values, it behaves like a max-heap.")

    with tab4:
        st.markdown("### ❌ Missed Deadline Tasks")
        if missed:
            st.dataframe(pd.DataFrame([t.__dict__ for t in missed]), use_container_width=True)
        else:
            st.success("No missed tasks. Excellent optimization!")

    with tab5:
        st.markdown("### 📄 Auto Generated Performance Report")
        st.code(report)
        OUTPUT_DIR.mkdir(exist_ok=True)
        write_schedule_csv(schedule, OUTPUT_DIR / "optimized_schedule.csv")
        write_text_report(report, OUTPUT_DIR / "schedule_report.txt")
        save_timeline_chart(schedule, OUTPUT_DIR / "timeline_chart.png")
        save_summary_chart(metrics, OUTPUT_DIR / "summary_chart.png")
        st.success("Reports and charts saved inside outputs/ folder.")

except Exception as e:
    st.error(f"Input error: {e}")

# Pushup Tracker

This program is a Python command-line tool that logs your pushups to a CSV, pushes each entry to GitHub, and shows charts and a GitHub-style heatmap in a Streamlit dashboard.

## The Problem:

I wanted a faster way to track my pushups instead of just using my notes app: type one command after a set, have it saved and backed up automatically, and see my progress in charts later.

## How it Works:

1. src/log.py takes the number of pushup reps from the command line.
2. It appends a timestamped row to Data/pushups.csv.
3. It commits and pushes the CSV to GitHub. If the push fails for any reason the row is still saved locally.
4. src/dashboard.py reads the CSV with pandas and shows a calendar heatmap of daily totals, a table, and a bar chart of each set.

![System design](Docs/DrawIOWorkflow.png)

## Tech Stack:

- Language: Python 3
- Libraries: argparse, csv, subprocess, pandas, plotly, streamlit
- Tools: git
- Data Storage: CSV file stored in the GitHub repo

## Setup:

1. Clone the repo and enter it:

```
git clone https://github.com/aryanallu2259/CS193Final
cd CS193Final
```

2. Install the required libraries:

```
pip install -r requirements.txt
```

3. Log a set of pushups:

```
python src/log.py 20
```

Sample output:

```
Logged 20 pushups
```

This creates a row like 2026-11-24T22:41:07,20 to Data/pushups.csv. It then tries to push to GitHub, but it needs write access to the repo. Without this access it will output "Saved locally, but GitHub push failed", and the entry is still saved locally.

4. Open the dashboard:

```
streamlit run src/dashboard.py
```

It opens at http://localhost:8501. With no data available yet it displays "No pushups logged yet".

## Roadmap
- [X] Take reps as CLI input
- [X] Save each entry to a CSV with a timestamp
- [X] Auto commit and push entries to GitHub
- [X] Streamlit dashboard with table and bar chart
- [X] GitHub-style calendar heatmap of daily pushups (Schedule feature)
- [ ] Email daily metrics
- [ ] Log pushups by email or text
- [ ] Share results on social media

## Demo:
Video Walkthrough: https://youtu.be/9IfoDGJTXrY 
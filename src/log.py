import argparse
import csv
import subprocess
from datetime import datetime
from pathlib import Path


#Log a pushup set from the command line.

#Usage: python src/log.py 25

#Built this around this file's location so that the program works from any folder.
CSV_PATH = Path(__file__).resolve().parent.parent / "Data" / "pushups.csv"
REPO_ROOT = CSV_PATH.parent.parent


def append_entry(reps):
    #Checks the size and the existance of the file and without this the header row would never get written.
    needs_header = not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0
    #newline stops windows from adding blank rows which are redundant.
    with CSV_PATH.open("a", newline="") as f:
        writer = csv.writer(f)
        if needs_header:
            writer.writerow(["timestamp", "reps"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), reps])

def push_to_github(reps):
    #Runs git through subprocess instead of GitPython so there is one less dependency or point of error.
    #It also reuses the git login already set up on the device.
    def git(*args):
        #cwd is set to the repo root so the program can work no matter where it is run from.
        subprocess.run(["git", *args], cwd=REPO_ROOT, check=True)

    try:
        git("add", "Data/pushups.csv")
        git("commit", "-m", f"Log {reps} pushups")
        git("push")
    except subprocess.CalledProcessError:
        #The row is already saved so if a push fails it isn't lost and can be pushed on the next successful push.
        print("Saved locally, but GitHub push failed. Please check your connection.")

def main():
    parser = argparse.ArgumentParser(description="Log a pushup set.")
    parser.add_argument("reps", type=int, help="number of pushups in this set")
    args = parser.parse_args()
    append_entry(args.reps)
    print(f"Logged {args.reps} pushups")
    push_to_github(args.reps)

if __name__ == "__main__":
    main()
import csv
import os

LOG_FILE = "study_log.csv"
GOAL_FILE = "goal.txt"


def load_logs():
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, newline="") as f:
        return list(csv.DictReader(f))


def get_goal():
    if not os.path.exists(GOAL_FILE):
        return 2.0
    with open(GOAL_FILE) as f:
        try:
            return float(f.read().strip())
        except ValueError:
            return 2.0


def set_goal():
    try:
        goal = float(input("Daily target hours: "))
        if goal <= 0:
            print("Enter a number greater than 0.\n")
            return
        with open(GOAL_FILE, "w") as f:
            f.write(str(goal))
        print("Goal updated!\n")
    except ValueError:
        print("Invalid number.\n")


def add_session(logs):
    subject = input("Subject: ").strip()
    topic = input("Topic: ").strip()
    try:
        hours = float(input("Hours studied: "))
        if hours <= 0:
            print("Hours must be positive.\n")
            return
    except ValueError:
        print("Invalid hours.\n")
        return

    row = {"subject": subject, "hours": str(hours), "topic": topic}
    logs.append(row)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["subject", "hours", "topic"])
        if f.tell() == 0:
            writer.writeheader()
        writer.writerow(row)
    print("Session saved!\n")


def view_summary(logs):
    if not logs:
        print("No study logs yet.\n")
        return

    totals = {}
    for r in logs:
        totals[r["subject"]] = totals.get(r["subject"], 0.0) + float(r["hours"])

    total_hrs = sum(totals.values())
    goal = get_goal()
    pct = (total_hrs / goal) * 100

    print("\n--- Subject Summary ---")
    for sub, hrs in totals.items():
        print(f"{sub}: {hrs:.1f} hrs")
    print(f"Total Studied: {total_hrs:.1f} hrs | Target: {goal:.1f} hrs ({pct:.0f}%)\n")


def view_history(logs):
    if not logs:
        print("No sessions recorded yet.\n")
        return
    print("\n--- Session History ---")
    for i, r in enumerate(logs, 1):
        print(f"{i}. {r['subject']} - {r['topic']} ({float(r['hours']):.1f} hrs)")
    print()


def main():
    logs = load_logs()
    while True:
        print("1. Add session\n2. View summary & goal\n3. View history\n4. Set study goal\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_session(logs)
        elif choice == "2":
            view_summary(logs)
        elif choice == "3":
            view_history(logs)
        elif choice == "4":
            set_goal()
        elif choice == "5":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
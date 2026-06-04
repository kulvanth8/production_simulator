import tkinter as tk
from tkinter import scrolledtext, messagebox
import random
import threading
import time

# Statistics
success = 0
failures = 0
retries = 0

# --------------------------
# Helper Functions
# --------------------------

def update_stats():
    success_label.config(text=f"Success: {success}")
    failure_label.config(text=f"Failures: {failures}")
    retry_label.config(text=f"Retries: {retries}")

def log(msg):
    log_box.insert(tk.END, f"{msg}\n")
    log_box.see(tk.END)

# --------------------------
# Disconnect Test
# --------------------------

def disconnect_test():
    global success, failures

    if random.random() > 0.5:
        success += 1
        log("✅ Network Stable")
    else:
        failures += 1
        log("❌ Network Disconnect Detected")

    update_stats()

# --------------------------
# Retry Test
# --------------------------

def retry_test():
    global success, failures, retries

    for i in range(1, 4):

        if random.random() > 0.5:
            success += 1
            log(f"✅ Success on Retry {i}")
            update_stats()
            return

        retries += 1
        log(f"⚠ Retry {i} Failed")

    failures += 1
    log("❌ All Retries Failed")

    update_stats()

# --------------------------
# High Concurrency Test
# --------------------------

def worker(user_id):
    global success, failures

    time.sleep(random.uniform(0.1, 1))

    if random.random() > 0.1:
        success += 1
    else:
        failures += 1

def concurrency_test():

    log("🚀 Starting 1000 Concurrent Users...")

    threads = []

    for i in range(1000):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    log("✅ Concurrency Test Completed")

    update_stats()

# --------------------------
# Invalid Input Test
# --------------------------

def invalid_input_test():
    global success, failures

    test_inputs = [
        "",
        None,
        "@@@###",
        "DROP TABLE users;",
        "A" * 5000
    ]

    for value in test_inputs:

        if value == "" or value is None:
            failures += 1
            log(f"❌ Invalid Input Rejected: {value}")
        else:
            success += 1
            log("✅ Input Processed")

    update_stats()

# --------------------------
# Instability Test
# --------------------------

def instability_test():
    global success, failures

    issues = [
        "Packet Loss",
        "Server Timeout",
        "Slow Response",
        "Network Drop"
    ]

    log("⚠ Starting Instability Test")

    for _ in range(10):

        issue = random.choice(issues)

        log(f"Detected: {issue}")

        if random.random() > 0.3:
            success += 1
        else:
            failures += 1

        update_stats()
        root.update()
        time.sleep(1)

    log("✅ Instability Test Finished")

# --------------------------
# Generate Report
# --------------------------

def generate_report():

    report = f"""
PRODUCTION FAILURE SIMULATION REPORT
====================================

Successes : {success}
Failures  : {failures}
Retries   : {retries}

Status : {"PASSED" if success > failures else "FAILED"}

====================================
"""

    with open("production_report.txt", "w") as f:
        f.write(report)

    messagebox.showinfo(
        "Report Generated",
        "production_report.txt created successfully."
    )

# --------------------------
# GUI
# --------------------------

root = tk.Tk()
root.title("Production Failure Simulation Suite")
root.geometry("900x600")

title = tk.Label(
    root,
    text="Production Failure Simulation Suite",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(
    frame,
    text="Disconnect Test",
    width=20,
    command=disconnect_test
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    frame,
    text="Retry Test",
    width=20,
    command=retry_test
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    frame,
    text="High Concurrency",
    width=20,
    command=concurrency_test
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    frame,
    text="Invalid Inputs",
    width=20,
    command=invalid_input_test
).grid(row=1, column=1, padx=5, pady=5)

tk.Button(
    frame,
    text="Instability Test",
    width=20,
    command=instability_test
).grid(row=2, column=0, padx=5, pady=5)

tk.Button(
    frame,
    text="Generate Report",
    width=20,
    command=generate_report
).grid(row=2, column=1, padx=5, pady=5)

# Stats
stats_frame = tk.Frame(root)
stats_frame.pack(pady=10)

success_label = tk.Label(stats_frame, text="Success: 0", font=("Arial", 12))
success_label.pack(side=tk.LEFT, padx=20)

failure_label = tk.Label(stats_frame, text="Failures: 0", font=("Arial", 12))
failure_label.pack(side=tk.LEFT, padx=20)

retry_label = tk.Label(stats_frame, text="Retries: 0", font=("Arial", 12))
retry_label.pack(side=tk.LEFT, padx=20)

# Logs
log_box = scrolledtext.ScrolledText(root, width=100, height=20)
log_box.pack(pady=10)

root.mainloop()
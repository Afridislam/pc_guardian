import tkinter as tk
import time
from monitor import get_cpu_usage, get_ram_usage, get_disk_usage

# FPS counter variables
last_time = time.time()
frame_count = 0

def update_stats():
    global last_time, frame_count

    cpu = get_cpu_usage()
    ram = get_ram_usage()
    disk = get_disk_usage()

    cpu_label.config(text=f"CPU Usage: {cpu:.1f}%")
    ram_label.config(text=f"RAM Usage: {ram:.1f}%")
    disk_label.config(text=f"Disk Usage: {disk:.1f}%")

    # FPS calculation
    frame_count += 1
    now = time.time()
    elapsed = now - last_time

    if elapsed >= 1.0:
        fps = frame_count / elapsed
        fps_label.config(text=f"Refresh FPS: {fps:.1f}")
        frame_count = 0
        last_time = now

    root.after(100, update_stats)   # ~10 FPS refresh

# GUI Window
root = tk.Tk()
root.title("PC Guardian - Health Monitor")
root.geometry("320x240")
root.resizable(False, False)

title_label = tk.Label(root, text="PC Guardian", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

cpu_label = tk.Label(root, text="CPU Usage: --%", font=("Arial", 12))
cpu_label.pack(pady=5)

ram_label = tk.Label(root, text="RAM Usage: --%", font=("Arial", 12))
ram_label.pack(pady=5)

disk_label = tk.Label(root, text="Disk Usage: --%", font=("Arial", 12))
disk_label.pack(pady=5)

fps_label = tk.Label(root, text="Refresh FPS: --", font=("Arial", 11, "italic"))
fps_label.pack(pady=10)

update_stats()
root.mainloop()

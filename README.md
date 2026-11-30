# Digital File Storage & Transfer Estimator

CS-117: Introduction to ICT – Lab 10 (Computational Thinking & Python Fundamentals)

## Purpose

This program estimates how much storage a collection of files needs and how long it would take to upload them. It takes the number of files, the average file size (MB) and the upload speed (Mbps), then calculates:

- total storage in MB and GB
- ideal transfer time in seconds and minutes

The transfer time is simplified: it ignores real-world overhead, congestion and server limits.

## Requirements

- Python 3.x (no extra libraries needed)

## How to Run

**In Thonny:** open `lab10_estimator.py` and click Run.

**From a terminal:**

Windows:

```
cd PATH_TO_LAB10_FOLDER
python lab10_estimator.py
```

(If `python` does not work, try `py lab10_estimator.py`.)

macOS / Linux / Ubuntu:

```
cd PATH_TO_LAB10_FOLDER
python3 lab10_estimator.py
```

## Example Input / Output

Input:

```
Enter your name: Ayesha
Enter number of files: 20
Enter average file size in MB: 50
Enter upload speed in Mbps: 100
```

Output:

```
Student: Ayesha
Total storage (MB): 1000.0
Approx. total storage (GB): 0.9765625
Ideal transfer time (seconds): 80.0
Ideal transfer time (minutes): 1.3333333333333333
```

## How It Works

1. `input()` returns text, so numeric values are converted with `int()` / `float()`.
2. `total_mb = file_count * average_size_mb`
3. `total_gb = total_mb / 1024`
4. `total_megabits = total_mb * 8` (1 byte = 8 bits)
5. `transfer_seconds = total_megabits / upload_speed_mbps`
6. `transfer_minutes = transfer_seconds / 60`

## Files

- `lab10_estimator.py` – main program
- `first_program.py` – Task 1 introductory program

## Author / Group Information

- Name: ____________________
- Roll No: ____________________
- Group (if applicable): ____________________
- Instructor: ____________________
- Course: CS-117 Introduction to ICT

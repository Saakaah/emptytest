# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
# Algorithm: INPUT values -> COMPUTE storage and transfer time -> OUTPUT results

# --- INPUT (input() returns text, so convert to int/float) ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# --- PROCESSING ---
total_mb = file_count * average_size_mb      # total storage in megabytes
total_gb = total_mb / 1024                   # 1 GB = 1024 MB
total_gb_rounded = round(total_gb, 2)        # same value rounded to 2 decimal places
total_megabits = total_mb * 8                # 1 byte = 8 bits, so MB -> megabits
transfer_seconds = total_megabits / upload_speed_mbps   # ideal time = size / speed
transfer_minutes = transfer_seconds / 60

# --- OUTPUT ---
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Total storage (GB, rounded):", total_gb_rounded)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Upload Speed (Mbps):", upload_speed_mbps)


# Digital File Storage and Transfer Estimator
# This program calculates storage and ideal transfer time.

# Taking input from the user
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Calculating total storage
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Converting megabytes into megabits
total_megabits = total_mb * 8

# Calculating transfer time
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Displaying results
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

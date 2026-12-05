
# Digital File Storage and Transfer Estimator
# This program calculates storage and ideal transfer time.

# Taking input from the user
student_name = input("Enter your name: ")

file_count = int(input("Enter number of files: "))
while file_count <= 0:
    print("Invalid input! Number of files must be greater than 0.")
    file_count = int(input("Enter number of files again: "))

average_size_mb = float(input("Enter average file size in MB: "))
while average_size_mb <= 0:
    print("Invalid input! File size must be greater than 0.")
    average_size_mb = float(input("Enter average file size again: "))

upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
while upload_speed_mbps <= 0:
    print("Invalid input! Upload speed must be greater than 0.")
    upload_speed_mbps = float(input("Enter upload speed again: "))
upload_speed_MBps = upload_speed_mbps / 8

# Calculating total storage
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Converting megabytes into megabits
total_megabits = total_mb * 8

# Calculating transfer time
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Displaying results
print()
print("========== STORAGE ESTIMATION REPORT ==========")
print("Student Name:", student_name)
print("-----------------------------------------------")
print("Total Number of Files:", file_count)
print("Average File Size:", average_size_mb, "MB")
print("Total Storage Required:", total_mb, "MB")
print("Approximate Storage Required:", total_gb, "GB")
print("-----------------------------------------------")
print("Upload Speed:", upload_speed_mbps, "Mbps")
print("Upload Speed:", upload_speed_MBps, "MBps")
print("Estimated Transfer Time:", transfer_seconds, "seconds")
print("Estimated Transfer Time:", transfer_minutes, "minutes")
print("===============================================")
print("Thank you for using the Storage Estimator!")

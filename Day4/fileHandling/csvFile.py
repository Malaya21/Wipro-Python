
# Program to handle operations with CSV file (Comma-Separated Values)
# This script reads student information and appends it to a CSV file

import csv  # Import the CSV module to work with CSV files

# Open the student.csv file in append mode ("a") to add new records without deleting existing data
# newline="" is required to ensure proper handling of line breaks in CSV files
f = open("student.csv","a",newline="")

# Create a CSV writer object that will help us write data rows to the CSV file
a = csv.writer(f)

# Note: This line was commented out as it was used as a header row template
# a.writerow(["studentID", "rollno", "name", "mobileno"])

# Take student ID as input and convert it to integer
studentid = int(input("Enter student id:"))

# Take roll number as input and convert it to integer
rollno = int(input("Enter your roll number") )

# Take student name as input (remains as string)
name = input("Enter your name")

# Take mobile number as input and convert it to integer
mobileno = int(input("Enter your mobile no"))

# Write the student data as a new row in the CSV file
# The data is passed as a list [studentid, rollno, name, mobileno]
a.writerow([studentid,rollno,name,mobileno])

# Note: This print statement is commented out - uncomment it to show a success message
# print("student record has saved")

# Close the file to save the changes and free up system resources
f.close()
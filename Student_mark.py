# Student-mark-calculator# Student Marks Calculator

maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total
total = maths + python + chemistry

# Calculate average
average = total / 3

# Assign grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display results
print("\n----- Student Mark Details -----")
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)

names = ["Aarav", "Diya", "Rohan", "Sneha", "Kabir",
         "Meera", "Arjun", "Isha", "Vivaan", "Anaya"]
marks = [78, 92, 65, 88, 45, 73, 59, 95, 81, 67]

top_index = marks.index(max(marks))
low_index = marks.index(min(marks))
average = sum(marks) / len(marks)

above_average = 0
for m in marks:
    if m > average:
        above_average += 1

print("Topper:", names[top_index], "with", marks[top_index], "marks")
print("Lowest scorer:", names[low_index], "with", marks[low_index], "marks")
print("Class average:", round(average, 2))
print("Students above average:", above_average)


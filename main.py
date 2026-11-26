import csv
class StudentAnalyer:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def calculate_average(self):
        return sum(self.marks)/len(self.marks)
    def evaluate_performance(self):
        average=self.calculate_average()
        if average>=90:
            return "Excellent"
        elif average>=75:
            return "Good"
        elif average>=60:
            return "Average"
        else:
            return "Needs Improvement"
students=[]
with open('students.csv','r') as file:
    reader=csv.reader(file)
    next(reader)
    for row in reader:
        name=row[0]
        marks=[
            int(row[1]),
            int(row[2]),
            int(row[3])
        ]
        student=StudentAnalyer(name,marks)
        students.append(student)
results = []

print("\nSTUDENT PERFORMANCE REPORT")
print("--------------------------")

for student in students:

    average = student.calculate_average()

    performance = student.evaluate_performance()

    print("\nName:", student.name)
    print("Average:", round(average, 2))
    print("Performance:", performance)

    results.append({
        "name": student.name,
        "average": round(average, 2),
        "performance": performance
    })


# 6. Save results into CSV
with open("results.csv", "w", newline="") as file:

    fieldnames = ["name", "average", "performance"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(results)


print("\nResults saved successfully!")

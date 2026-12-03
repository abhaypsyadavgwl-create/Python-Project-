import pandas as pd

n = int(input())
records = []

for _ in range(n):
    name, marks, attendance = input().split()
    records.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance),
    })

df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True],
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Name Marks Attendance")
    for student in eligible.itertuples(index=False):
        print(student.Name, student.Marks, student.Attendance)

print("Total eligible students:", len(eligible))

import csv


def department_counts(path):
    counts = {}
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            dept = row["department"]
            if dept in counts:
                counts[dept] = counts[dept] + 1
            else:
                counts[dept] = 1
    return counts


print(department_counts("staff.csv"))

# Output:
# {'IT': 3, 'Finance': 2, 'HR': 1, 'Security': 2}
def load_students(filename):
    students = []

    with open(filename, "r", encoding = "utf-8") as f:
        lines = f.readlines()

    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue

        parts = line.split(",")
        if len(parts) != 6:
            continue

        Student_ID = int(parts[0].strip())
        math_score = int(parts[1].strip())
        physics_score = int(parts[2].strip())
        programming_score = int(parts[3].strip())
        english_score = int(parts[4].strip())
        attendance = int(parts[5].strip())


        student = {
            "student_id": Student_ID,
            "math": math_score,
            "physics": physics_score,
            "programming": programming_score,
            "english": english_score,
            "attendance": attendance
        }
        students.append(student)

    return students

def average_score(student):
    total = (
        student["math"]
        + student["physics"]
        + student["programming"]
        + student["english"]
    )
    return total / 4


def add_average_scores(students):
    for s in students:
        s["avg_score"] = average_score(s)


def print_student_averages(students):
    for s in students:
        print(f"{s['student_id']}: avg={s['avg_score']:.2f}")


def class_subject_averages(students):
    total_math = 0
    total_physics = 0
    total_programming = 0
    total_english = 0

    for s in students:
        total_math += s['math']
        total_physics += s['physics']
        total_programming += s['programming']
        total_english += s['english']

    n = len(students)

    return {
        "math": total_math / n,
        "physics": total_physics / n,
        "programming": total_programming / n,
        "english": total_english / n
    }

def overall_class_average(students):
    total = 0

    for s in students:
        total += s["avg_score"]

    return total / len(students)


def print_class_summary(students):
    subject_avgs = class_subject_averages(students)
    overall_avg = overall_class_average(students)

    print("\nClass Averages:")
    print(f"Math: {subject_avgs['math']:.2f}")
    print(f"Physics: {subject_avgs['physics']:.2f}")
    print(f"Programming: {subject_avgs['programming']:.2f}")
    print(f"English: {subject_avgs['english']:.2f}")

    print(f"\nOverall class average: {overall_avg:.2f}")

def top_students(students, n = 5):
    sorted_students = sorted(students, key = lambda s: s["avg_score"], reverse = True)
    return sorted_students[:n]

def print_top_students(students, n = 5):
    top = top_students(students, n)

    print(f"\nTop {n} Students: ")
    for s in top:
        print(
            f"ID {s['student_id']} | "
            f"Avg: {s['avg_score']:.2f} | "
            f"Math: {s['math']} | "
            f"Physics: {s['physics']} | "
            f"Programming: {s['programming']} | "
            f"English: {s['english']}"
        )

def at_risk_students(students, min_avg=65, min_attendance=80):
    risk = []

    for s in students:
        if s["avg_score"] < min_avg or s["attendance"] < min_attendance:
            risk.append(s)

    return risk

def print_at_risk_students(students, min_avg=65, min_attendance=80):
    risk = at_risk_students(students, min_avg, min_attendance)

    print(f"\nAt-Risk Students (avg < {min_avg} OR attendance < {min_attendance}):")

    if not risk:
        print("None 🎉")
        return

    for s in risk:
        print(
            f"ID {s['student_id']} | "
            f"Avg: {s['avg_score']:.2f} | "
            f"Attendance: {s['attendance']} | "
            f"Math: {s['math']} | Physics: {s['physics']} | "
            f"Programming: {s['programming']} | English: {s['english']}"
        )

def main():
    students = load_students("students.csv")

    if not students:
        print("No students loaded.")
        return

    add_average_scores(students)
    print_student_averages(students)
    print_class_summary(students)
    print_top_students(students, 5)
    print_at_risk_students(students, 65, 80)

if __name__ == "__main__":
    main()

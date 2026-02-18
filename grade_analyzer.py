# ---------------- Task 1 ----------------
def process_scores(students):
    averages = {}

    for name, scores in students.items():
        if len(scores) == 0:
            avg = 0
        else:
            avg = round(sum(scores) / len(scores), 2)

        averages[name] = avg

    return averages


# ---------------- Task 2 ----------------
def classify_grades(averages):
    classified = {}

    # thresholds defined INSIDE function (as required)
    A = 90
    B = 75
    C = 60

    for name, avg in averages.items():

        if avg >= A:
            grade = 'A'
        elif avg >= B:
            grade = 'B'
        elif avg >= C:
            grade = 'C'
        else:
            grade = 'F'

        classified[name] = (avg, grade)

    return classified


# ---------------- Task 3 ----------------
def generate_report(classified, passing_avg=70):

    print("===== Student Grade Report =====")

    total_students = len(classified)
    passed = 0
    failed = 0

    for name, (avg, grade) in classified.items():

        status = "PASS" if avg >= passing_avg else "FAIL"

        if status == "PASS":
            passed += 1
        else:
            failed += 1

        print(f"{name:<7} | Avg: {avg:>5.2f} | Grade: {grade} | Status: {status}")

    print("===============================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# ---------------- Main Block ----------------
if __name__ == "__main__":

    students = {
        "Alice": [80, 90, 88, 87],
        "Bob": [60, 65, 63, 62],
        "Clara": [95, 98, 94, 98]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)
# Week 6 - Grade Report Analyzer
# Kaiden Blanchard
# Repository:

def analyze_grades(filename):
    total_score = 0
    student_count = 0
    highest_score = -1
    lowest_score = 101
    highest_student = ""
    lowest_student = ""
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                # Bug fix: allowing to skip empty lines to avoid parsing errors now.
                if not line:
                    continue
                parts = line.split(",")

                if len(parts) != 2:
                    print(f"Warning: Skipping malformed line -> {line}")
                    continue
                name = parts[0].strip()
                try:
                    score = float(parts[1].strip())
                except ValueError:
                    print(f"Warning: Invalid score for {name}. Line skipped.")
                    continue
                student_count += 1
                total_score += score
                if score > highest_score:
                    highest_score = score
                    highest_student = name
                if score < lowest_score:
                    lowest_score = score
                    lowest_student = name
        if student_count == 0:
            print("No valid student records found.")
            return
        average = total_score / student_count
        print("\n========== Grade Report ==========")
        print(f"Students Processed : {student_count}")
        print(f"Average Score      : {average:.2f}")
        print(f"Highest Score      : {highest_score:.1f} ({highest_student})")
        print(f"Lowest Score       : {lowest_score:.1f} ({lowest_student})")
        print("==================================")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
def main():
    filename = input("Enter the grade file name: ")
    analyze_grades(filename)
if __name__ == "__main__":
    main()
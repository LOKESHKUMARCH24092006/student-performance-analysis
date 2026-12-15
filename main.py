"""Run the student performance analysis application."""

from data_analysis import (
    analyze_student_data,
    get_subject_averages,
    get_top_students,
)
from data_generation import generate_student_data
from visualization import plot_subject_averages


def main() -> None:
    students = analyze_student_data(generate_student_data())

    passed = students[students["Result"] == "Passed"]
    failed = students[students["Result"] == "Failed"]

    print(f"Passed students: {len(passed)}")
    print(passed.to_string(index=False))

    print(f"\nFailed students: {len(failed)}")
    print(failed.to_string(index=False))

    print("\nTop 10 students:")
    print(get_top_students(students).to_string(index=False))

    plot_subject_averages(get_subject_averages(students))


if __name__ == "__main__":
    main()

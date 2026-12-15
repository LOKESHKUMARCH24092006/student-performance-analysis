"""Generate a reproducible student marks dataset."""

import numpy as np
import pandas as pd


SUBJECTS: tuple[str, ...] = ("Maths", "Science", "English")


def generate_student_data(
    num_students: int = 100,
    seed: int = 42,
) -> pd.DataFrame:
    """Return student IDs and random marks from 0 to 100 for each subject."""
    if num_students < 1:
        raise ValueError("num_students must be at least 1")

    rng = np.random.default_rng(seed)
    marks = rng.integers(0, 101, size=(num_students, len(SUBJECTS)))

    students = pd.DataFrame(marks, columns=list(SUBJECTS))
    students.insert(
        0,
        "Student ID",
        [f"S{student_number:03d}" for student_number in range(1, num_students + 1)],
    )
    return students

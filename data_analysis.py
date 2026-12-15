"""Analyze student marks and summarize performance."""

import math
from numbers import Real

import numpy as np
import pandas as pd

from data_generation import SUBJECTS


def analyze_student_data(
    students: pd.DataFrame,
    passing_mark: float = 40,
) -> pd.DataFrame:
    """Validate marks, then return a copy with averages and pass/fail results."""
    _validate_passing_mark(passing_mark)

    if not isinstance(students, pd.DataFrame):
        raise TypeError("students must be a pandas DataFrame")

    missing_columns = [subject for subject in SUBJECTS if subject not in students.columns]
    if missing_columns:
        raise ValueError(
            "Missing required subject columns: " + ", ".join(missing_columns)
        )

    subject_marks = students.loc[:, list(SUBJECTS)]
    missing_value_columns = [
        subject for subject in SUBJECTS if subject_marks[subject].isna().any()
    ]
    if missing_value_columns:
        raise ValueError(
            "Missing marks in subject columns: " + ", ".join(missing_value_columns)
        )

    non_numeric_columns = [
        subject
        for subject in SUBJECTS
        if not pd.api.types.is_numeric_dtype(subject_marks[subject])
        or pd.api.types.is_bool_dtype(subject_marks[subject])
        or pd.api.types.is_complex_dtype(subject_marks[subject])
    ]
    if non_numeric_columns:
        raise TypeError(
            "Marks must be real numeric values; invalid subject columns: "
            + ", ".join(non_numeric_columns)
        )

    out_of_range_columns = [
        subject
        for subject in SUBJECTS
        if subject_marks[subject].lt(0).any() or subject_marks[subject].gt(100).any()
    ]
    if out_of_range_columns:
        raise ValueError(
            "Marks must be between 0 and 100 inclusive; invalid subject columns: "
            + ", ".join(out_of_range_columns)
        )

    analyzed = students.copy()
    analyzed["Average"] = subject_marks.mean(axis=1)
    passed_every_subject = subject_marks.ge(passing_mark).all(axis=1)
    analyzed["Result"] = np.where(passed_every_subject, "Passed", "Failed")
    return analyzed


def _validate_passing_mark(passing_mark: float) -> None:
    if isinstance(passing_mark, bool) or not isinstance(passing_mark, Real):
        raise TypeError("passing_mark must be a finite number between 0 and 100")
    if not 0 <= passing_mark <= 100 or not math.isfinite(passing_mark):
        raise ValueError("passing_mark must be a finite number between 0 and 100")


def get_top_students(
    students: pd.DataFrame,
    count: int = 10,
) -> pd.DataFrame:
    """Rank by full-precision average, breaking ties by ascending student ID."""
    if count < 0:
        raise ValueError("count must not be negative")

    return students.sort_values(
        by=["Average", "Student ID"],
        ascending=[False, True],
    ).head(count)


def get_subject_averages(students: pd.DataFrame) -> pd.Series:
    """Return the average mark for each subject."""
    return students.loc[:, list(SUBJECTS)].mean()

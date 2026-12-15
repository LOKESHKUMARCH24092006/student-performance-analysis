"""Create charts for student performance results."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_subject_averages(subject_averages: pd.Series) -> None:
    """Display a bar chart of average marks by subject."""
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.barplot(
        x=subject_averages.index,
        y=subject_averages.values,
        color="steelblue",
    )
    plt.title("Average Marks by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks (out of 100)")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.show()

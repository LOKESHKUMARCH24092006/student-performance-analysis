# Student Performance Analysis

A Python-based data analysis project that generates synthetic student marks, evaluates academic performance, ranks students, and visualizes subject-wise averages.

**Developer:** [LOKESHKUMARCH24092006](https://github.com/LOKESHKUMARCH24092006)  
**Project Type:** Python Data Analysis  
**Python Version:** 3.12  
**Status:** Initial working version

---

## Project Overview

Student Performance Analysis is a modular Python application developed to demonstrate fundamental data analysis, data validation, statistical calculations, and visualization.

The application generates a reproducible dataset of 100 students and evaluates their performance across three subjects:

- Mathematics
- Science
- English

It calculates individual student averages, determines pass/fail results, identifies top-performing students, and visualizes average marks across subjects.

## Features

- **Synthetic Data Generation:** Generates 100 student records with unique IDs and randomly generated marks between 0 and 100.
- **Data Validation:** Checks required columns, missing values, numeric data types, mark ranges, and passing thresholds.
- **Performance Analysis:** Calculates individual student averages.
- **Pass/Fail Classification:** A student passes only when every subject mark is at least 40.
- **Student Ranking:** Ranks students by full-precision average marks, using ascending student ID as the tie-breaker.
- **Subject Analysis:** Calculates average marks for each subject.
- **Data Visualization:** Displays a subject-wise average marks chart using Matplotlib and Seaborn.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| NumPy | Reproducible random data generation |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |

## Project Structure

```text
StudentPerformance/
│
├── data_generation.py
├── data_analysis.py
├── visualization.py
├── main.py
├── Untitled-1.ipynb
├── .gitignore
└── README.md
```

### Module Responsibilities

**1. data_generation.py**

- Defines the subject schema.
- Generates reproducible synthetic student records.
- Assigns unique student IDs.

**2. data_analysis.py**

- Validates student marks and input thresholds.
- Calculates student averages.
- Performs pass/fail classification.
- Ranks students.
- Calculates subject averages.

**3. visualization.py**

- Creates a subject-wise average marks bar chart.
- Uses Matplotlib and Seaborn.

**4. main.py**

- Integrates all modules.
- Executes the complete analysis workflow.
- Displays results and the visualization.

## Installation and Setup

### Prerequisites

- Python 3.12 or compatible Python 3 version
- Git
- Visual Studio Code (recommended)

### 

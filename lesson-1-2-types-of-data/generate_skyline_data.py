# generate_skyline_data.py
# Lesson 1.2: Types of Data and Where to Find It
# Author: [Archana]
# Date: [12/2/2026]
#
# Generates a synthetic dataset of 100 fictional course enrollment reords
# illustrating the four scales of measurement (nominal, ordinal, interval,
# ratio). Saves the result as slyline_enrollments.csv.

import random
import numpy as np
import pandas as pd
from datetime import date

random.seed(123)
np.random.seed(123)
n_enrollment_id= 100
# Course name (nominal scale: categorical with no order)
course_name = np.random.choice(
    ["Python for Beginners", "SQL Bascis", "Tableau Fundamentals", "Statistics 101"],
    size=n_enrollment_id,
    p=[0.4, 0.25, 0.20, 0.15],
)

# final_grade (ordinal scale: ordered categories with unequal gaps)
final_grade= np.random.choice(
    ["F","D","C","B","A"],
    size=n_enrollment_id,
    p=[0.05, 0.10, 0.20, 0.35, 0.30],
)

# Year of enrollment (interval scale: ordered with equal gaps, no true zero)
enrollment_year = np.random.randint(2022, 2026, size=n_enrollment_id)

# # Total spent in dollars (ratio scale: ordered, equal gaps, true zero)
# total_spent = np.random.normal(loc=250, scale=80, size=n_customers)
# total_spent = np.round(total_spent, 2)
# total_spent = np.maximum(total_spent, 0)

# hours_studied (ratio scale)
hours_studied= np.random.poisson(lam=30, size=n_enrollment_id)

# enrollment_id (nominal: numerical-looking labels with no order)
enrollment_id = [f"ENR-{random.randint(10000, 999999)}" for _ in range(n_enrollment_id)]

# completion_status (nominal scale: categorical with no order)
completion_status = np.random.choice(
    ["Completed", "Dropped", "In Progress"],
    size=n_enrollment_id,
    p=[0.4, 0.25, 0.35],
)

skyline_enrollments = pd.DataFrame({
    "enrollment_id": enrollment_id,
    "course_name": course_name,
    "enrollment_year": enrollment_year,
    "final_grade": final_grade,
    "hours_studied": hours_studied,
    "completion_status" : completion_status
})

print(skyline_enrollments.head(10))
print(f"\nShape: {skyline_enrollments.shape}")
print(f"\nColumn types:\n{skyline_enrollments.dtypes}")

output_path = "skyline_enrollments.csv"
skyline_enrollments.to_csv(output_path, index=False)
print(f"\nDataset saved to {output_path}")


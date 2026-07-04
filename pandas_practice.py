import os
import sys

venv_site_packages = os.path.join(os.path.dirname(__file__), ".venv", "Lib", "site-packages")
if os.path.exists(venv_site_packages) and venv_site_packages not in sys.path:
    sys.path.insert(0, venv_site_packages)

import pandas as pd

# Create a simple DataFrame
students = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "City": ["London", "New York", "Tokyo"],
    }
)

print("Students table:")
print(students)
print("\nAverage age:", students["Age"].mean())
print("\nStudents aged 30 or more:")
print(students[students["Age"] >= 30])

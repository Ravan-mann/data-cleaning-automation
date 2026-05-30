# Data Cleaning Automation

## Overview

Data Cleaning Automation is a simple Python project that demonstrates how to automate common data preprocessing tasks using Pandas.

The project reads customer data from a CSV file, cleans the dataset by handling missing values and duplicate records, generates basic summary statistics, and exports the cleaned data for further analysis.

This project is designed for beginners who want to learn data cleaning and automation using Python.

---

## Features

- Load data from a CSV file
- Remove duplicate records
- Handle missing values automatically
- Calculate summary statistics
- Export cleaned data to a new CSV file
- Simple and beginner-friendly implementation

---

## Project Structure

```text
data-cleaning-automation/
│
├── customers.csv
├── cleaned_customers.csv
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python 3
- Pandas

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/data-cleaning-automation.git
cd data-cleaning-automation
```

### Create a Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## Running the Project

Execute the following command:

```bash
python main.py
```

---

## Sample Input Dataset

### customers.csv

```csv
CustomerID,Name,Age,City,Sales
1,John,25,New York,500
2,Alice,30,Chicago,700
3,Bob,,Houston,600
4,John,25,New York,500
5,Emma,28,,800
6,David,35,Chicago,900
```

---

## Data Cleaning Operations

The script performs the following preprocessing steps:

### 1. Duplicate Removal

Removes duplicate rows from the dataset.

### 2. Missing Value Handling

- Missing Age values are replaced with the average age.
- Missing City values are replaced with "Unknown".

### 3. Data Export

The cleaned dataset is saved as:

```text
cleaned_customers.csv
```

---

## Example Output

### Console Output

```text
Original Data:
   CustomerID   Name   Age      City  Sales
0           1   John  25.0  New York    500
1           2  Alice  30.0   Chicago    700
2           3    Bob   NaN   Houston    600
3           4   John  25.0  New York    500
4           5   Emma  28.0       NaN    800
5           6  David  35.0   Chicago    900

Data Cleaning Summary
-------------------------
Total Records: 6
Average Age: 28.6
Total Sales: 4000

Cleaned data saved as cleaned_customers.csv
```

---

## Learning Outcomes

By completing this project, you will learn:

- Data loading with Pandas
- Data preprocessing techniques
- Missing value treatment
- Duplicate detection and removal
- CSV file handling
- Basic data analysis automation

---

## Future Improvements

- Add data visualization using Matplotlib
- Support Excel files (.xlsx)
- Generate automated reports
- Build a graphical user interface (GUI)
- Add logging and error handling

---

## Author

Mann

Python • Data Analytics • Automation
# Data Cleaning Automation

A simple Python project that automates basic data cleaning tasks.

## Features

- Remove duplicate records
- Handle missing values
- Generate summary statistics
- Export cleaned dataset

## Technologies

- Python
- Pandas

## Run

```bash
pip install -r requirements.txt
python main.py
```

## Output

Generates:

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

- cleaned_customers.csv
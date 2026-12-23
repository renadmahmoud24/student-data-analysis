# Student Data Analysis

A Python project that reads students' marks from a text file and calculates statistics, **without using built-in functions** like `sum()`, `max()`, `min()` or `sort()`.

## What it calculates
- Maximum and minimum mark, with the student's name
- Maximum and minimum average, with the student's name
- Standard deviation (population)
- Quartiles (Q1, Q2, Q3) and IQR
- Most frequent mark

All results are exported to `output.json`.

## Implemented from scratch
- Selection sort
- Median and quartiles
- Standard deviation using `pow()` and `math.sqrt()`
- Error handling with `try` / `except`

## Files
- `student_data_analysis.py`: the main code
- `student_data.txt`: input data (student name followed by marks)
- `output.json`: the calculated results

## How to run
```
python student_data_analysis.py
```

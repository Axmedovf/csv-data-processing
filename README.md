# CSV Data Processing

A simple Python project for processing CSV data with Pandas.

## Overview

This project reads data from a CSV file, filters rows by condition, calculates a new column, sorts the results, and saves the processed data into a new CSV file.

## Features

* Load data from a CSV file
* Filter rows by salary value
* Add a new calculated column (`tax`)
* Sort rows by salary
* Export processed data to a new CSV file

## Files

* `project2.py` — main Python script
* `data.csv` — input dataset
* `final.csv` — processed output dataset
* `README.md` — project documentation

## Technologies

* Python
* Pandas

## How it works

The script performs the following steps:

1. Reads the input CSV file
2. Keeps only rows where salary is greater than or equal to 1000
3. Creates a new `tax` column equal to 20% of salary
4. Sorts the data by salary in descending order
5. Saves the final result to a new CSV file

## Run the project

```python
py project2.py
```

## Example output

The output file `final.csv` contains:

* filtered rows
* calculated tax values
* sorted salary data

## Purpose

This project demonstrates basic CSV data processing and automation with Python and Pandas.

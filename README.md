# CSV Cleaning Pipeline(Python)

A simple, modular data-cleaning pipeline written in Python. 
Takes a messy CSV file, cleans whitespace, removes empty rows, handles missing values, and outputs a clean CSV file. 

## Features 
- Safe CSV loading with error handling 
- Whitespace trimming for all string fields 
- Removal of empty rows 
- Conversion of empty string to None 
- Saves output with new filename, "cleaned_<filename>.csv"
- Functions following ETL structure 

## Technologies 
- Python 3 
- built in csv module 

## How to run 

- Enter csv file name when prompted. Eg 
- Input: sample_data.csv
- Output: cleaned_sample_data.csv

## Example 

Input file: `sample_data.csv`

```csv
name,age,city
 Alice ,22,Sydney
,, 
Bob, , Melbourne

Output file: cleaned_sample_data.csv

name,age,city
Alice,22,Sydney
Bob,,Melbourne

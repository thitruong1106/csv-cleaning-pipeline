import csv

def load_csv(path: str):
        """
        Load CSV file into a list of dictionary 
        Returns: A list of row dict if successful, else None
        """
        try:
            with open(path, 'r', newline='', encoding='utf-8') as file: 
                reader = csv.DictReader(file)
                rows = list(reader) #convert object into a list 
                #check if file is empty (no rows at all )
                if not rows: 
                    print("File is empty")
                    return None
                return rows 
        except FileNotFoundError: 
            print(f"File not found: {path}")
            return None 
        except Exception as e:
            print(f"Error reading files {e}")
            return None

def remove_empty_rows(rows: list[dict]) -> list[dict]:
    """
    Removes row where All values are empty strings 

    Args: 
        rows: list of row dictionaries
    Returns: 
        List of rows dictionaries where at least one value is non-empty
    """
    filter_data = [] #where i will store rows without empty strings 
    for row in rows: #loop through each row 
        has_real_value = False #start assuming no real values 
        #Check each value in rows 
        for value in row.values(): 
             if value != "": #if value is not empty 
                  has_real_value = True
                  break #stop checking this row, as we foudn something 
        if has_real_value:
             filter_data.append(row) #append rows that have values 
    return filter_data
         
def trim_whitespace(rows: list[dict]) -> list[dict]:
    """
    Strip whitespaces of all string values in each row: 
    Args: 
        rows: list of row dictionaries: 
    Returns: 
        List of cleaned row Dictionaries
    Example:  Every string values has .strip() applied "Alice  " == "Alice"
    """
    cleaned_data = [] #Where we will strong cleaned dictionaries 
    for row in rows: 
        cleaned_row = {} #create new dictionary here 
        for key, value in row.items(): 
            if isinstance(value, str):
                cleaned_row[key] = value.strip()
            else: #else it is a number 
                cleaned_row[key] = value #key the value the same 
        #apend the compleded cleaned dictionary  
        cleaned_data.append(cleaned_row)
    return cleaned_data                
         
def convert_empty_to_none(rows: list[dict]) -> list[dict]:
    """
    Convert empty values to None. Example, "" -> None

    Args:
        rows: list of row dictionaries 
    Returns: 
        List of row dictionaries with empty strings replaced by None 
    """
    cleaned_data = [] #where we will store the cleaned dictionaries 
    for row in rows: #for each row in list of rows
        cleaned_row = {} #store dictionary here 
        #now we look at the items, key and values 
        for key, value in row.items():
            if value == "": #if the value is equal an empty string 
                cleaned_row[key] = None #return it as none 
            else: 
                cleaned_row[key] = value #otherwise it stays the same 
        cleaned_data.append(cleaned_row)
    return cleaned_data

def clean_data(rows: list[dict]) -> list[dict]:
    """
    Run the full cleaning pipeline on loaded rows 
    1. trim whitespace
    2. remove empty rows 
    3. convert empty values to None
    
    Returns: 
        List of fully cleaned row dictionary
    """
    #with the rows we will trim the white space first, so calling whitespace function 
    #where we will store the final cleaned data 
    rows = trim_whitespace(rows) #clean white spaces for every rows
    rows = remove_empty_rows(rows) #remove empty rows 
    rows = convert_empty_to_none(rows)
    return rows

import os 

def save_cleaned_csv(path: str, rows: list[dict]) -> bool:
    """
    Saves cleaned rows to a new CSV files. 

    The new file name: clean_<original_name>.csv

    Args: 
        path: Original CSV file 
        rows: List of cleaned row dictionaries 

    Return: 
        True if saved successful, False otherwise.
    """
    try: 
        filename = os.path.basename(path) #get the filename
        #split name into name and extense so file.csv 
        name, ext = os.path.splitext(filename)
        #create a new file name 
        new_filename = f"cleaned_{name}{ext}"
        #write data to file name 
        with open(new_filename, 'w', newline='', encoding='utf-8') as file: 
            if not rows: 
                print("Warning: No rows to write !")
                #still create file, but the file will be empty 
                writer = csv.DictWriter(file, fieldnames=[])
                writer.writeheader()
            else:
                #get header from first row key 
                headers = rows[0].keys()
                #create a dictwrite with those headers 
                writer = csv.DictWriter(file, fieldnames=headers)
                #write header row 
                writer.writeheader()
                #write all data rows 
                writer.writerows(rows)
        #after writing successfuly 
        print(f"Successfully saved cleaned data to: {new_filename}")
        print(f"Total rows writter: {len(rows)}")
        return True #true is it saved succesfully 
    #handle errors 
    except FileNotFoundError: 
        print(f"Error: File not found for path: {path}")
        return False
    except Exception as e: 
        print(f"Error: {e}")
        return False

def summarize_data(rows: list[dict]) -> None:
    """
    Print summary statistic for the cleaned data. 

    Args:
        rows: list of cleaned row dictionary (already cleaned)

    Prints: 
        - Total number of rows 
        - List of column names 
        - For each column count of None values and non-missing value 
    """
    #First check if theres row 
    if not rows:
        print("No data to summarize")
        return 
    print("===== Data Summary =====")
    #total number of rows 
    total_rows = len(rows)
    print(f"Total rows: {total_rows}\n")
    print()
    #Get column names from first row keys. 
    columns = list(rows[0].keys()) 
    print("Columns:")
    #For each column count None value 
    for column in columns: 
        print(f"- {column}:")
        #initialise a count 
        missing_count = 0 
        non_missing_count = 0 
        #Count through all rows in that one column 
        for row in rows: 
            value = row.get(column) #return none, if a column is missing 
            if value is None: 
                missing_count += 1 
            else: 
                non_missing_count+= 1
            #print the counts for column
        print(f" * missing: {missing_count}")
        print(f" * non missing: {non_missing_count}")
    print("="*20) 
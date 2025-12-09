import csv

#function that loads csv safely 
def load_csv(path):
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

def remove_empty_rows(rows):
    #rows = list of dictionarys 
    #if ALL value in a row are empty strings "" remove that row 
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
         
def trim_whitespace(rows):
    #Every string values has .strip() aplpied "Alice  " == "Alice"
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
         
def convert_empty_to_none(rows):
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

#pipelien must process data in this excat order 
"""
    1.trim_whitespace
    2.remove empty rows 
    3.convert empty value to noen
"""

def clean_data(rows):
    #with the rows we will trim the white space first, so calling whitespace function 
    #where we will store the final cleaned data 
    rows = trim_whitespace(rows) #clean white spaces for every rows
    rows = remove_empty_rows(rows) #remove empty rows 
    rows = convert_empty_to_none(rows)
    return rows

import os 
def save_cleaned_csv(path, rows):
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

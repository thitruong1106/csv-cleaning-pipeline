#ask user for input for a csv file 
from cleaner import load_csv, clean_data, save_cleaned_csv, summarize_data

def main(): 
    #asking user for csv file path 
    user_in_path = input("Enter csv file path: ").strip() 
    #load data 
    loaded_data = load_csv(user_in_path)
    #if loading failed, return none 
    if loaded_data is None: 
        print("Failed to load CSV file.Exiting... ")
        return #exit the program 
    #store original row count before cleaning 
    original_row_count = len(loaded_data)
    #Clean the data 
    cleaned_data = clean_data(loaded_data) #store the cleaned data in cleaned_data
    #summarise the data 
    summarize_data(cleaned_data)
    #Save the cleaned data 
    success = save_cleaned_csv(user_in_path, cleaned_data)
    #sumary 
    if success: #if data is saved succesfully 
        print("\n" + "="*50)
        print("Cleaning complete")
        print(f"{original_row_count} rows loaded -> {len(cleaned_data)} rows cleaned and saved")
        print("="*50)
    else: #Not saved successfully 
        print("Failed to save cleaned data")

#run main function 
if __name__ == "__main__":
    main()
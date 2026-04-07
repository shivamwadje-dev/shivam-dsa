import csv

with open(r"C:\Users\Dell\Desktop\loan_data_cleaned.csv", 'r', newline='', encoding='utf-8') as file:
    csv_reader = csv.reader(file)
    
    header = next(csv_reader)
    print("Header:", header)
    
    for row in csv_reader:
        print(row)
    
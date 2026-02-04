'''
csv.file: Comma Separated Values
    - used for storing tabular data (spreadsheets, databases)
    - each line represents a row, and each value is separated by a comma
    
    name,age,course,active,city
    John,30,"Math|Science",true,New York
    Jane,25,"History|Art",false,Los Angeles

csv.DictWriter: --> write rows as dictionaries to a CSV file
    with open('students.csv', 'w', newline='') as file:
        fields=["id", "name", "score"]
        writer=csv.DictWriter(file,fieldnames=fields)
        writer.writeheader()

What is fieldnames?
    - CSV file needs a header row
    - fieldnames tell the writer which column names to use and in which order
'''

import csv
data=[
    ["name", "age", "city"],
    ["Jane", 25, "Los Angeles"],
    ["Alice", 28, "Chicago"]
]

#writing to CSV file
with open('/Users/nhuly/Desktop/Nhu/Programs/JSON/people.csv', 'w', newline='') as file:
    writer=csv.writer(file)
    writer.writerows(data)

#reading from CSV file
with open('/Users/nhuly/Desktop/Nhu/Programs/JSON/people.csv', 'r') as file:
    reader=csv.reader(file)
    for row in reader:
        print(row)

#writing Rows using Dictionaries
with open('/Users/nhuly/Desktop/Nhu/Programs/JSON/students.csv', 'w', newline='') as file:
    fields=["id", "name", "score"]
    writer=csv.DictWriter(file,fieldnames=fields)
    writer.writeheader()
    writer.writerow({"id":1, "name":"Ulisses", "score":95})
    writer.writerow({"id":2, "name":"Maria", "score":88})

'''
TinyDB: Lightweight database
    - stores data in JSON format
    - a simple noSQL database stored in a JSON file

Query: Used to build queries for searching and filtering data in TinyDB
'''
from tinydb import TinyDB, Query
db=TinyDB('/Users/nhuly/Desktop/Nhu/Programs/JSON/students_db.json', indent=4)
db.truncate()  #clear existing data
db.insert({"name":"Ulisses", "age":28, "city": "Mountain House"})
db.insert({"name":"Maria", "age":22, "city": "San Francisco"})
print(db.all())


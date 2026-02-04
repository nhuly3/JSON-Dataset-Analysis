#11/18/2025
'''
JSON: JavaScript object notation
    - lightweight formaat for storing and exchanging data
    - API, web application, configuration files, data storage

    {
        "name": "John",
        "age": 30,
        "course": ["Math", "Science"],
        "active": true,
        "city": "New York"
    },

    {
        "name": "Jane",
        "age": 25,
        "course": ["History", "Art"],
        "active": false,
        "city": "Los Angeles"
    }

    To import JSON, you have to install it.

csv.file: Comma Separated Values
    - used for storing tabular data (spreadsheets, databases)
    - each line represents a row, and each value is separated by a comma

'''

#converting JSON string to Python object (json.loads)
import json

json_str='{"name": "John", "age": 30, "city": "New York", "active": true}'
data=json.loads(json_str)
print(data)
print(type(data))

#convert Python object to JSON string (json.dumps)
student={
    "name": "Jane",
    "age": 25,
    "course": ["History", "Art"]}

json_data=json.dumps(student, indent=4)
print(json_data)
print(type(json_data))

#reading JSON from a file (json.load)
with open('/Users/nhuly/Desktop/Nhu/Programs/JSON/data.json', 'r') as file:
    data=json.load(file)
    print(data)

#writing JSON to a file (json.dump)
person={
    "name": "Alice",
    "age": 28,
    "courses": ["Biology", "Chemistry"]
    }
with open('/Users/nhuly/Desktop/Nhu/Programs/JSON/person.json', 'w') as file:
    json.dump(person,file,indent=4)
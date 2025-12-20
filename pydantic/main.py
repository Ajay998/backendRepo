import requests 
from models import Student, Module

url = 'https://raw.githubusercontent.com/bugbytes-io/datasets/master/students_v2.json'

response = requests.get(url)
data = response.json()
# print(data)

# data.append({
#         "id": "48dda775-785d-41e3-b0dd-26a4a2f7722f",
#         "name": "Justin Holden",
#         "date_of_birth": "2010-08-22",
#         "GPA": "3.23",
#         "course": "Philosophy",
#         "department": "Arts and Humanities",
#         "fees_paid": 'true'
#     })

# data[-1]['modules'].append({
#     "id": 101,
#     "name": "Introduction to Philosophy",
#     "professor": "Dr. Smith",
#     "credits": 10,
#     "registration_code": "PHIL101"
# })


# for student in data:
#     model = Student(**student)
#     print(model)

schema = Module.model_json_schema()
with open('module_schema.json', 'w') as f:
    import json
    json.dump(schema, f, indent=4)
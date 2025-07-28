'''1. Student Score Analysis
Description:
Given an array of student objects like this:
const students = [
  { name: "Akash", marks: 87 },
  { name: "Meena", marks: 92 },
  { name: "Rahul", marks: 76 },
  { name: "Priya", marks: 95 },
  { name: "Vikram", marks: 63 },
  { name: "Sneha", marks: 89 },
  { name: "Karan", marks: 54 },
  { name: "Divya", marks: 99 },
  { name: "Sanjay", marks: 81 },
  { name: "Anita", marks: 70 }
];
Task Requirements:
Filter students who scored above 90.
Convert names to uppercase using map().
Sort by marks descending.
Calculate average marks using reduce().
'''
students = [
  { 'name': "Akash", 'marks': 87 },
  { 'name': "Meena", 'marks': 92 },
  { 'name': "Rahul", 'marks': 76 },
  { 'name': "Priya", 'marks': 95 },
  { 'name': "Vikram", 'marks': 63 },
  { 'name': "Sneha", 'marks': 89 },
  { 'name': "Karan", 'marks': 54 },
  { 'name': "Divya", 'marks': 99 },
  { 'name': "Sanjay", 'marks': 81 },
  { 'name': "Anita", 'marks': 70 }
]
above90=[stu for stu in students if stu['marks']>90]
for s in  above90:
    print(s)

# for i in students:
#     if i['marks']>90:
#         print(i)

# for j in students:
#     a= j['name'].upper()
#     print(a)
    

m=list(map(lambda x:x['name'].upper(),students))
print(m)

sort = sorted(students, key=lambda x: x["marks"], reverse=True)
for s in sort:
    print(s)

'''2. Email Verifier and Formatter
Description:
Given an array of email IDs:
const emailList = [
  "john.doe@gmail.com",
  "JANE.SMITH@yahoo.com",
  "  alice@outlook.com ",
  "bob_the_builder@protonmail.com",
  "charlie123GMAIL.COM",
  "emma.watson@gmail.com",
  "test.user@YAHOO.COM ",
  "mike@icloudcom",
  " nina99@zoho.com",
  "user@example.com "
];
Task Requirements:
Trim whitespaces and convert all emails to lowercase.
Validate whether each email contains @ and ends with .com.
Count how many are valid.
'''
emailList = [
  "john.doe@gmail.com",
  "JANE.SMITH@yahoo.com",
  "  alice@outlook.com ",
  "bob_the_builder@protonmail.com",
  "charlie123GMAIL.COM",
  "emma.watson@gmail.com",
  "test.user@YAHOO.COM ",
  "mike@icloudcom",
  " nina99@zoho.com",
  "user@example.com "]
import re
mail=[email.strip().lower() for email in emailList]
print(mail)
v_mail=[email for email in mail if re.match(r'[\w\.]+@[\w\.]+.com$',email)]
print(v_mail)
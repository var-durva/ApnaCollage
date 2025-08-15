# #Ques 1: Store following word meanings in a python dictionary.
dic = {"table":{"a piece of furniture", "list of facts & figures"}, "cat": "a small animal"}
print(dic)
#
# #Ques2: You are given a list of subject for students. Assume one classroom is required for 1 subject.
# #How many classrooms are needed by all students.
collection = {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}
print(len(collection))
#
# #Ques3: WAP to enter marks of 3 subjects from the user and store them in a dictionary.
# #Start with an empty dictionary & add one by one. Use subject name as key & marks as value.
dic1= {}
x = int(input("Enter maths subject marks: "))
dic1.update({"Maths": x})

x = int(input("Enter chemistry subject marks: "))
dic1.update({"Chemistry": x})

x = int(input("Enter physics subject marks: "))
dic1.update({"Physics": x})

print(dic1)

#Ques4: Figure out a way to store 9 & 9.0 as separate values in the set.
value = (9, "9.0")
print(value)

values = {
    ("float", 9.0),
    ("int", 9)
}
print(values)

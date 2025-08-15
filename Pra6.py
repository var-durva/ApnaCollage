# Create a new file "practice.txt" using python. Add the following data in it.
#Hi everyone.
#we are learning File I/O.
# using Python
# I like programming in Python.

with open("practice.txt", "w") as f:
    data_write = f.write("Hi everyone.\nwe are learning File I/O.\nusing Python\nI like programming in Python.")


with open("practice.txt", "r") as f:
    data_read = f.read()



#WAF that replace all occurrences of "python" with "java" in above file.
new_data= data_read.replace("Python", "Java")
print(new_data)

with open("practice.txt", "w") as f:
    f.write(new_data)

#Seach if the word "learing" exists in the file or not.

word = "learning"
with open("practice.txt", "r") as f:
    data = f.read()
    if data.find(word) != -1:
        print("Found")
    else:
        print("Not Found")


#WAF to find which line of the file does the word "learning"  occur first. Print -1 if word not found.

def data_checking():
    new_data= data_read
    print(new_data)
    with open("practice.txt", "w") as f:
        f.write(new_data)

new_data= data_read.replace("Python", "Java")
print(new_data)

with open("practice.txt", "w") as f:
    f.write(new_data)

#Seach if the word "learing" exists in the file or not.

word = "learning"
with open("practice.txt", "r") as f:
    data = f.read()
    if (data.find(word) != -1):
        print("Found")
    else:
        print("Not Found")

def check_for_line():
    word = "learning"
    data = True
    line_no = 1
    with open("practice.txt", "r") as f:
        while data:
            data = f.readline()
            if (word in data):
                print(line_no)
                return
            line_no += 1
        else:
            return -1
print(check_for_line())


#From a file containing numbers separated by comma, print the count of even numbers.
count = 0
with open("practice.txt", "w") as f:
    data = f.write("1, 2, 3 , 46, 37, 679, 48")
    print(data)

with open("practice.txt", "r") as f:
    data = f.read()
    nums = data.split(",")
    for val in nums:
        if (int(val) %2  == 0):
            count +=1

print(count)























































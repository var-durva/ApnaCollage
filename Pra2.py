#1. WAP to ask user to names of their 3 favorite movies & store them in the list.

#approch 1
# movies = []
# mov1= input("Enter first favorite movie name: ")
# mov2= input("Enter second favorite movie name: ")
# mov3= input("Enter third favorite movie name: ")
#
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
#
# print(movies)

#approch 2
# movies = []
# mov= input("Enter first favorite movie name: ")
# movies.append(mov)
# mov= input("Enter second favorite movie name: ")
# movies.append(mov)
# mov= input("Enter third favorite movie name: ")
# movies.append(mov)

# print(movies)


#approch 3
# movies = []
# movies.append(input("Enter first favorite movie name: "))
# movies.append(input("Enter second favorite movie name: "))
# movies.append(input("Enter third favorite movie name: "))

# print(movies)


#A palindrome is a word, number, phrase, or sequence that
# reads the same forward and backward (ignoring spaces, punctuation, and capitalization). [Ex. maam]


#2. WAP to check if a list contains a palindrome of elemets.
list1 = [1,2,1]
list2=list1.copy()
list2.reverse()
list3 = [1,2,3]
list4=list3.copy()
list4.reverse()
if list1==list2:
    print("list contains a palindrome.")
if list4 ==list1:
    print("palindrome.")
else:
    print('No palindrome in the list.')


#3. WAP to count the number of students with the "A" grade in the following rule.
list = ["C", "D", "A", "A", "B", "B", "A"]
print(list.count("A"))

#4. Store the above values in a list & sort them from "A", to "D"

list.sort()
print(list)










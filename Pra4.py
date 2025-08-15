# #1.Print numbers from 1 to 100.
# i = 1
# while i <=100:
#     print(i)
#     i+=1
#
#
# #2. Print numbers from 100 to 1.
# i = 100
# while i >=1:
#     print(i)
#     i-=1

#3. Print the multiplication table of a number n.
# n = int(input("The enter number: "))
#while loop
# i = 1
# while i <=20:
#     print(n*i)
#     i+=1

# # for loop
# for i in range(21):
#     print(n * i)

#4. Print the elements of the following lisr using a loop:
#[1,4,9,16,25,36, 49, 64, 81,100]
#approch1: while loop
# squares=[]
# i = 1
# while i<=10:
#     squares.append(i**2)
#     i+=1
# print(squares)
#
# #approch2: for loop
# square=[]
# for i in range(1,11):
#     square.append(i**2)
# print(square)
#
# #approch3: for loop but in shorter way
# squareNum= [i**2 for i in range(1, 11)]
# print(squareNum)
#
# #direct printing one by one from the list
# list =[1,4,9,16,25,36, 49, 64, 81,100]
#
# for i in list:
#     print(i)

#5. Search for a number x in this below tuple
# number=(1,4,9,16,25,36, 49, 64, 81,100)
#
# x = int(input("Enter the value of x: "))
#approch1:
# if x in number:
#     print("x is belong to the given tuple.")
# else:
#     print("Not exist x value in the tuple.")

#approch2:
# i=0
# while i < len(number):
#     if (number[i] ==x):
#         print("Found")
#         break
#     else:
#         print("Finding...")
#     i+=1
# print("End the loop.")

#6. WAP to find the sum of first n natural numbers
# n = int(input("Enter value of n: "))
# #using while loop
# i=1
# sum = 1
# while i <= n:
#     sum+=i
#     i+=1
#
# print("Total sum", sum)
#
# #using for loop
# sum=1
# for i in range(1, n+1):
#     sum+=i
# print("Total sum", sum)

#6. WAP to find the factorial of first n natural numbers
n = int(input("Enter value of n: "))

#while loop
i=1
fac=1
while i <= n:
    fac*=i
    i+=1
print(f"Factorial of the number {n}: ", fac)

#for loop
fac = 1
for i in range(1, n+1):
    fac*=i
print(f"Factorial of the number {n}:", fac)


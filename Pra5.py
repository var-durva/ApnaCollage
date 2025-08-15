#averge of 3 numbers
def avg(a, b, c):
    avg = (a+b+c)/3
    print(avg)
    return avg

avg(1,3,2)

# Print the length of the list.
cities = ["Delhi", "Gurgaon", "Noida", "Pune", "Mumbai"]
heroes = ["Thor", "Ironman", "Shaktimaa"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)

#WAF to print the elements of a list in a single line.

def print_list(list):
    for item in list:
        print(item, end=", ")

print_list(heroes)
print( )

#WAF to find the factorial of n.

def cal_fac(n):
    fac = 1
    for i in range(1, n+1):
        fac*=i
    print(fac)
cal_fac(3)

# WAF to convert USD to INR.
def convert_curr(USD):
    INR = USD * 85
    print(f"American {USD}$ is equal to Rs{INR} Indian rupees.")

convert_curr(int(input("Enter Dollor amount: ")))

#Identify a number that is odd or even.
def num(a):
    if a%2 == 0:
        print(f"{a} is in even number.")
    else:
        print(f"{a} is in odd number.")

num(int(input("Enter an number: ")))
num(6)

















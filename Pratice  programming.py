#varaible
name=input("Enter the name: ")
age=int(input("Enter the age: "))
department=input("enter the department: ")
college=input("Enter the college name: ")
print("name",name)
print("Age",age)
print("dept",department)
print("college",college)
print("\n")



#LOOPS
for i in range(1,21):
    print(i)


print("\n")
for n in range(1,21):
    if(n%2==0):
        print(n)
print("\n")

#FUNCTION

def multiple(m):
    print(m*m)
    
multiple(5)
print("\n")

def check_even_odd(n):
    if n % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

num = int(input("Enter a number: "))
check_even_odd(num)
print("\n")

#LISTS

lan=["python","c","C++","java","HTML"]
for i in lan:
    print(i)
lan.append("javascript")
print(lan)
lan.remove("c")
print(lan)
print(len(lan))


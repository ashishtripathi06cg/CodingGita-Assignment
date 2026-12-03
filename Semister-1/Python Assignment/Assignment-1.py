############### Variable and Variable Naming ###############
#==============                              ===============


#=====Question-1 =====#
name = "Raju"
print("Name:",name)

#=====Question-1 =====#
student_name ="Aman"
print("Student Name:",student_name)

#=====Question-1 =====#
student_name = "Ravi"
print("student Name:",student_name)

#=====Question-1 =====#
# Issue: Variable name cannot begin with a number (1student_name)
student_name = "Rohan"
print("student name:", student_name)

#=====Question-5 =====#
#Issue: variable cannot contain hypens in between.(student-name)
student_name = "Rohan"
print("student name:", student_name)

#=====Question-6 =====#
#Issue: No Issue valid variable, you can simply print
student_name = "Neha"
student_age = 20

print("Name:", student_name)
print("Age:", student_age)

#=====Question-7 =====#
#Issue: No issue valid variable, you can simply print.
Student_Name = "Karan"
student_name = "Raj"

#=====Question-8 =====#
#Issues: here variable (_) is not present at (student age).
student_name = "Priya"
student_age = 19

print("Name:", student_name)
print("Age:", student_age)

#=====Question-9 =====#
#Issue: variable cannot start with num (2name).
name2 = "Amit"
student_age = 18

print("name:", name2)
print("age:", student_age)

#=====Question-10 =====#
#Issue: variable and variable value in print should be same (student_name).
college_name = "ABC College"
student_name ="Meera"

print("College:", college_name)
print("student:", student_name)

#=====Question-11 =====#
#Issue: No issues variable is ready to print.
First_name = "Raj"
Last_name = "patel"

print("Full name:", First_name, Last_name)

#=====Question-12 =====#
#Issue: (_) UNDERSCORE is not present in variable 1 (first name).
first_name = "Raj"
last_name  = "patel"

print("FULL NAME:", first_name,last_name)


#################################### Topic 2 ####################################
############### Print() Practice ###############
#==============                  ===============

#=====Question-13 =====#
Name= "Rahul Raj"
Age = 18
Cource = "B-tech"
City = "Patna"

print(f"My name is {Name}.I am {Age} Year old.I am studing in {Cource} and I Live in {City}")

#=====Question-14 =====#
Name="Aman Kumar"
Roll_Number=101
Branch="Computer Science"
Semister=1

print(f"My name is {Name}. My roll number is {Roll_Number}. I am Studing {Branch} in Semister{Semister}.")

# #=====Question-15 =====#
Name="Priya Sharma"
Age=19
Gender="Femail"
City="Jaipur"

print(f"My name is {Name}. I am {Age} year old. I am {Gender} and i Live in {City}.")

#=====Question-16 =====#
Brand="Samsung"
Model="Galaxy A55"
RAM = "8 GB"
Storage ="256 GB"

print(f"I have a {Brand} {Model} with {RAM} and {Storage} Storage.")

#=====Question-17 =====#
Name="Rohit Kumar"
JobRole="Software Developer"
Company="ABC Technology"
Experience="2years"

print(f"My name is {Name}. I work as a {JobRole} at {Company} and have {Experience} of experience.")

#=====Question-18 =====#
College="XYZ Institute of Technology"
Course="B-tech"
Branch="Information Technology"
City="Ahmedabad"

print(f"I am studing {Course} in {Branch} at {College} in {City}.")

#=====Question-19 =====#
Product="Laptop"
Brand="HP"
Price=55000
Quantity=1

print(f"I bought {Quantity} {Brand} {Product} for {Price} Rupee")

#=====Question-20 =====#
Name="Rahul Raj"
Father_Name="Rajesh Kumar"
Mother_Name="Sunita Kumar"
City="Patna"

print(f"My name is {Name}. My father name is {Father_Name}. My Mother name is {Mother_Name}. I live in {City}.")

#=====Question-21 =====#
Name="Neha Sharma"
Subject="Python Programming"
Marks=88
Grade="A"
Percentage=88.0

print(f"{Name} scored {Marks} marks in {Subject}. Her grade is {Grade} and her percentage is {Percentage}.")

# #=====Question-22 =====#
Brand="HP"
Model="Pavilion i5"
Processor="Intel core i5"
RAM="16 GB"
Storage="512 GB SSD"
Price=65000

print(f"I have an {Brand} {Model} with {Processor}, {RAM} RAM, {Storage}, and it costs {Price} Rupees.")

#=====Question-23 =====#
Movie="3 Idiots"
Genre="Comedy Drama"
Rating=8.4
Language="Hindi"
Release_Year=2009

print(f"{Movie} is a {Genre} movie in {Language}. It was Released in {Release_Year} and has a rating of {Rating}.")

#=====Question-24 =====#
Name="Arjun Patel"
Age=19
College="ABC Institute of Technology"
Branch="Computer Science"
Semister=1
City="Ahmedabad"
Percentage=87.5
Programming_Language="Python"

print(f"My name is {Name}. I am {Age} year old and I am Studing {Branch} in Semister {Semister} at {College} in {City}. I scored {Percentage} percent and my favorite Programing language is {Programming_Language}.  ")


############ END ##################
################################################# Topic 3##################################
############## Data Type and type()

#=====Question-21 =====#
#Issues: no Isuues valid type check.
# name="Riya"
# age = 20
# marks=85.5

# print("Name:", name)
# print("Age:", age)
# print("Marks:", marks)

# print("Name type:", type(name))
# print("Age type:", type(name))
# print("Marks type:", type(marks))

#=====Question-22 =====#
#Issue: data in variable (marks) and data in print (Marks) should be same 
# name="Riya"
# age = 20
# marks=85.5

# print("Name:", name)
# print("Age:", age)
# print("Marks:", marks)

# print("Name type:", type(name))
# print("Age type:", type(age))
# print("Marks type:", type(marks))

#=====Question-23 =====#
#Issues:no issue the string("18") is correct
# age="18"
# marks=85.5

# print("Marks:", marks)
# print("Age:", age)
# print("Age type:", type(age))
# print("Marks Type:", type(marks))

#=====Question-24 =====#
#Issues: No issues string and float is ready to print.
# age=18
# marks="85.5"

# print("Marks:", marks)
# print("Age:", age)
# print("Age type:", type(age))
# print("Marks Type:", type(marks))

#=====Question-25 =====#
name="Ravi"
age= 18
marks=90.5
passed= True

print("Name:", name)
print("Age:", age)
print("marks:", marks)
print("Passed:",passed)

print(type(name))
print(type(age))
print(type(marks))
print(type(passed))

#=====Question-26 =====#
#Issues: data present in variable (age) should also present in print(Age):
# name="Ravi"
# age= 18
# marks=90.5
# passed= True

# print("Name:", name)
# print("Age:", age)
# print("marks:", marks)
# print("Passed:",passed)

# print(type(name))
# print(type(age))
# print(type(marks))
# print(type(passed))

#=====Question-27 =====#
#Issues: No issue <stri> , <int> , <float> is ready to print.
# student_name="Karan"
# student_age=18
# student_marks=87.5

# print("student:", student_name)
# print("Age:", student_age)
# print("marks:",student_marks)

# print("student type:", type(student_name))
# print("Age Type:", type(student_age))
# print("Marks Type:", type(student_marks))

#=====Question-28 =====#
#Issues: no issues <stri> , <int> , <float> is ready to print.
student_name="Karan"
student_age=18
student_marks=87.5

print("student:", student_name)
print("Age:", student_age)
print("marks:",student_marks)

print("student type:", type(student_name))
print("Age Type:", type(student_age))
print("Marks Type:", type(student_marks))


# ###################################Topic 4###########################
################# Syntax Error and Debugging #############
#================                            #============

#Question 29:-
#issue is there name riya in not in double collen (Age)=>
name = "Riya"
age = 20

print("Name:", name)
print("Age:", age)

#Question 30:-
# Issue close bracket should be there )=>
name = "Aman"
age = 18

print("Name:", name)
print("Age:", age)


#Question 31:-
#issue variable (Student_name) should be same 
student_name = "Rohan"
student_age = 19
student_city = "Ahmedabad"

print("Name:", student_name)
print("Age:", student_age)
print("City:", student_city)

#Question 32:-
#Issue is there underscore is not present in print
student_name = "Neha"
student_age = 20
student_city = "Vadodara"

print("Name:", student_name)
print("Age:", student_age)
print("City:", student_city)

print("Name Type:", type(student_name))
print("Age Type:", type(student_age))
print("City Type:", type(student_city))

#Question 33:-
# there are three issue ("") is not present and variable of student_name should be same at both  and cosing bracket is not there
student_name = "Amit"
student_age = 18
student_college = "XYZ College"

print("Name:", student_name)
print("Age:", student_age)
print("College:", student_college)

print("Name Type:", type(student_name))
print("Age Type:", type(student_age))

#Question 34:-
# one issue closing bracket is not present at the last 
student_name = "Meera"
student_age = 20
student_college = "ABC College"

print("Name:", student_name)
print("Age:", student_age)
print("College:", student_college)
print("Name Type:", type(student_name))
print("Age Type:", type(student_age))
print("College Type:", type(student_college))


#Question 35:-
# NO issue the code is ready to print
student_name = "Raju"
student_age = 18
student_marks = 92.5
is_passed = True

print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Passed:", is_passed)

print("Name Type:", type(student_name))
print("Age Type:", type(student_age))
print("Marks Type:", type(student_marks))
print("Passed Type:", type(is_passed))

#Question 36:-
# one issue (_) should be ther ein first line
student_name = "Raju"
student_age = 18
student_marks = 92.5
is_passed = True

print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Passed:", is_passed)

#Question 37:-
# Issue total 4 issue (Name) , (closing bracket) , (Marks) , (Age) 
name = "Amit"
age = 18
marks = 91.5

print("Name:", name)
print("Age:", age)
print("Marks:", marks)

print("Name Type:", type(name))
print("Age Type:", type(age))
print("Marks Type:", type(marks))

#Question 38:-
# only one issue (closing bracket ) should be there in 3rd line
college_name = "ABC College"
student_name = "Riya"
student_age = 19

print("College:", college_name)
print("Student:", student_name)
print("Age:", student_age)
print("College Type:", type(college_name))

#Question 39:-
# issue is ther  we can use keywords as variable
class_name = "B.Tech"
student_name = "Ravi"

print("Class:", class_name)
print("Student:", student_name)


#Question 40:-
# Issue is there (S) is capital in output  and (closing bracket) is not present
student_name = "Ravi"
student_age = 18
student_marks = 89.5

print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Name Type:", type(student_name))
print("Age Type:", type(student_age))
print("Marks Type:", type(student_marks))

#Question 41:-
#Issue variable cannot start with number , underscore should be there in (student name) , closing bracket should be there at the second last print
student_name = "Ravi"
student_age = 18
student_marks = 89.5

print("Name:", student_name)
print("Age:", student_age)
print("Marks:", student_marks)
print("Name Type:", type(student_name))
print("Age Type:", type(student_age))
print("Marks Type:", type(student_marks))


#Question 42:-
# Issue 1. double collen is not there ,2.variable and printing value of age is not same 3. closing bracket is not present
name = "Karan"
age = "18"
marks = 87.5
college_name = "ABC College"

print=("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("College:", college_name)

print("Name Type:", type(name))
print("Age Type:", type(age))
print("Marks Type:", type(marks))
print("College Type:", type(college_name))











 






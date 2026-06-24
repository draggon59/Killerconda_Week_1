#Class notes from KillerKoda

#Part-1: Variables 

age = 45
year =  2026
birthyear = year - age
print(birthyear)


# Part-1: String Concatenation and input

greeting = "Good Morning!"
question = input(greeting + " What is your name? ")

username = input("What is your name? ")
print("Hello " + username + ", nice to meet you!")

#Part-1: Test Concatenation and input

username = input("What is your name? ")
emotion = input("How do you feel? ")
print(username + " is feeling " + emotion)

#Part-1: Extra Challenge Concatenation
print("Pleased to meet you " + username + "\n" + username + " is feeling " + emotion + " today!")


#Part-2: Numbers
#input() ALWAYS RETURNS A STRING TYPE, but you can tell Python exactly what variable type you want

#number = input("Enter a number")
#print(number + 5)

number = int(input("Enter a number: ")) #convert string into integer
print(number + 5)

#Part-2: Excercise 1

age = int(input("What is your age? "))
print (age - 1)

#Part-2: Excercise 2

number = int(input("Enter a number: "))
square = str(number **2)
orginal_num = str(number)
print("The square of " + orginal_num + " is " + square)

#Part-2: Excercise 3 - Area of a square

height = int(input("What is the height? "))
length = int(input("What is the length? "))
area = str(height * length)
#print(area)
print("Area of the square is: " + area)

#Part-2: Excercise 4 - Adding and Average

first_num = int(input("What is your first number? "))
second_num = int(input("What is your second number? "))
third_num = int(input("What is your third number? "))
total = str(first_num + second_num + third_num)
print("The sum of all three numbers is: " + total)
total = int(first_num + second_num + third_num)
avg = str(total / 3)
print("The avg of all three numbers is: " + avg)

#Part-2: Excercise 5 - Count backwards and forward

orginal_num = int(input("Please provide a number? "))
previous_number = str(orginal_num - 1)
next_number = str(orginal_num + 1)
print ("Previous number is: " + previous_number)
print ("Next number is: " + next_number)
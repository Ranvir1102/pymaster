s="Hello World"
print(type(s))
print(s[0])
print("Hello"[3])
l=len(s)
print(l)
print(s[len(s)-1])

#Slicing
#s[start:stop:step]
#String is Immutable

print(s[0:5:1])
print(s[1:5:1])
print(s[0:5:2])
print(s[0:5:])
print(s[:])
print(s[::-1]) #String Reverse
print(s[-5:])
print(s[-5:-9])
print(s[-5:-2])



a="PYTHON"

new_a="J"+a[1:]
print(new_a)
# print(a[7])


#concatenation(+)

fname="Ranvir"
lname="Srivastava"
full=fname+" "+lname
print(full)

#Repeatation(*)

print("Hello "*4)

#Membership( in / not in )

w="My name is ranvir"

b="ranvir" in w
c="Srivastava" not in w

print(b)
print(c)


# Escape Sequence

print("Hello \nWo\trld")


# Methods 

# example : lower()

s="Hello"
print(s.lower())

# function() - It performs a task, independent entity

# method() - It performs a task, it is always a part of group, called object

s1="        Hello"
print(s1.strip())

s2="Python is fun and python is powerful and Python is easy"
print(s2.find("Python"))
print(s2.find("python"))
# This method returns the first index of that string if found
print(s2.find("Python", 5))
print(s2.find("java"))

# Replace , Split , Join

s3="I love java, java is great"
print(s3.replace("java","python"))
print(s3.replace("java, ", ""))

s4 = " one two three "
print(s4.split())

s5 = "one,two,three,four"
print(s5.split(','))

# JOIN

words = ['Python','is','awesome']
print(' '.join(words))

b="abc123".isalnum()
print(b)

# f string 

name = "Ranvir"
score = 95.5

# Basic usage
print(f"Name: {name}")
print(f"Score: {score}")
print('My name is {} and my marks is {}'.format(name,score))

# Raw String

print(r"my \nname")











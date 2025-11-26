#string
name=input("enter you name :")
print("Your name is :", name)
print(type(name))

#int
age=int(input("Enter you age :"))
print("Your age is :", age)
print(type(age))

#float 
height=float(input("Enter yor height in mtrs:"))
print("your height is :", height)
print(type(height))

#list
hobbies=(input("Enter you Hobbies:"))
hobbies=hobbies.split(" ")
print("your hobbies are :", hobbies )
print(type(hobbies))

#tuple
favnum=input("enter 3 fav num :")
favnum=tuple(favnum.split(", "))
print("fav  number ", favnum)
print(type(favnum))

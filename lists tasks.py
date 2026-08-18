#Task1: Create a list of 5 integers and print it.
a=[10,2,3,40,5]
print(a)
#task2: Create a list containing integer, string, float and boolean values.
a=[23, 'sai', 20.9, 'true']
print(a)
#task3: Create an empty list using [].
a=[]
print(a)
#task4:Create an empty list using list().
a=[()]
print(a)
#task5:Create a list using range() and print it
a=list(range(10))
print(a)
#task6:Print the first element of a list
a=[10,20,30,40,50]
print("slicing using list:",a[0:1:])
#task7:Print the last element using negative indexing
a=[10,20,3,40,50]
print("slicing using list:",a[-1::1])
#task8:Print the second and fourth elements of a list
a=[10,20,30,40,50,60,70]
print("slicing using list:",a[2:5:2])
#task9:Access the middle element of a list
a=[10,20,30,40,50]
print("slicing using list:",a[2:3:])
#task10:Print the last three elements using slicing
a=[10,20,30,40,50,60,70]
print("sling using list:",a[4:7:])
#task11:Print the first four elements using slicing.
a=[10,20,30,40,50,60,70]
print("slicing using list:",a[0:4:])
#task12: Print alternate elements using slicing.
a=[10,20,30,40,50,60]
print("slicing using list:",a[0::2])
#task13:Reverse a list using slicing
a=[10,20,30,40,50]
print("slicing using list:",a[-1::-1])
#task14:Print every third element using slicing.
a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
print("slicing using list:",a[0::3])
#task15:Concatenate two lists using + operator
a=[1,2,3]
b=[4,5,6]
print(a+b)
#task16:Repeat a list four times using * operator
a=[34]
print(a*4)
#task17:Check whether a value exists using the in operator
a=[1,2,3,4,5]
print(2 in a)
#task18:Check whether a value does not exist using the not in operator
a=[1,2,3,4,5,6]
print(7 in a)
#task19:Create a list of names and print each name using indexing
a=['simha', 'vivek', 'aditya', 'sai']
print(a[0],a[1],a[2],a[3])
#task20: Create a list of colors and display the total number of elements using len().
a=['red', 'blue', 'yellow', 'orange']
print(len(a))
#task21:Create two different lists and combine them
a=[1,2,3,4]
b=[5,6,7]
print(a+b)
#task22:Create a mixed data type list and identify each element
a=[34,34.3,'simha','true']
print("int [0],float [1],str [2],bool [3]:",a)
#task23:Create a nested list and access one inner element
a=[[1,2,3],[4,5,6]]
print(a[1])
#task24:Write a program to print the first and last elements only
a=[1,2,3,4,5,6,7,8]
print("slicing using list:",a[0::7])
#task25:Print all elements except the first one using slicing
a=[1,2,3,4,5,6,7,8]
print("slincing using list:",a[1:8:])




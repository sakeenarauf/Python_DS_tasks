print("\nTask 1 : CREATING LISTS IN PYTHON ") 
# Step 1 : Creating a list of 5 fruits 
list_of_5_fruits = ["pomegranate", "cherry", "peach", "orange", "strawberry"]
# Step 2 : Printing the list
print("\nThe initial list of fruits :", list_of_5_fruits)
# Step 3 : Adding 1 fruit to the list 
list_of_5_fruits.append("mango")
print("After adding 1 fruit:", list_of_5_fruits)
# Step 4 : Removing 1 fruit from the list
list_of_5_fruits.remove("strawberry")
print("Final list after removing 1 fruit :", list_of_5_fruits)



print("\nTask2 2 : CREATING A TUPLE IN PYTHON ")
# Step 1 : Creating a tuple containing my name, age, and city
mytuple = ("Sakeena Rauf", 21, " faisalabad")
print("\nEntire Tuple :",mytuple)
# Step 2 : Printing each value using an index 
print("Printing 1st Element of tuple :",mytuple[0])
print("Printing 2nd value :",mytuple[1]) 
print("Printing 3rd element that is city : ",mytuple[2])


print("\nTask 3 : CREATING SETS IN PYTHON")
# Step 1 : Creating a set
myset = {1,2,3,4,2,3,5}
print("\ninitial Set of numbers : ",myset)
# Step 2 : Adding a number in the python set
myset.add(6)
print("The updated set after adding number 6 :", myset)


print("\nTask 4 : DICTIONARY IN PYTHON")
# Step 1 : Creating  a Dictionary
student = {
    'name': "Sakeena Rauf",
    "age" : 20,
    "Course" : ' Advance Python'                                                
    }
print("\nCreated Dictionary :", student)
# Step 2 : Printing the name
print("name :", student["name"])
# Step 3 : Updating the age
student["age"] = 21
print("After updating the age :", student)
# Step 4 : Adding a City
student["city"] = "Faisalabad"
print("After adding city in the dictionary :", student)
# Printing the updated Dictionary
print("The updated Dictionary is :", student)


print("\nTask 5 : CREATING A LIST AND CONVERTING IT INTO A SET")
# Step 1 : Creating a list of 10 numbers
numbers_list = [11,22,36,48,52,63,77,85,98,129]
print("\nThe initial printed list :", numbers_list)
# Step 2 : Converting the list into a set by using built-in set() constructor
my_set = set(numbers_list)
print("converted set :", my_set)
# step 3 : Printing the unique values
print("The unique values are : ")
for i in my_set :
    print(i)
    



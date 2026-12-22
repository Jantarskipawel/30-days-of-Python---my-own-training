#Python data type examples:
number1 = 2 #integer 
number2 = 3.5 #float 
number3 = 1+j #complex number
string = "Name"  #string
is_True = True #boolean
list = [1,2,3] #list
tuple = (1,5) #tuple
unique = {3.14, 9.81, 2.7} #set
dictionary = {"Name": "Paul", "Age": 18 }#dictionary

#Find euclidean distance between (2, 3) and (10, 8)
point1 = (2,3)
point2 = (10,8)
euclidean_distance = ((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)**0.5
print(euclidean_distance)

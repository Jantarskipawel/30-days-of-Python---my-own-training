#Exercises Level 1
#1
empty_tuple = tuple()
print(empty_tuple)
#2
imaginary_brothers = ('Oliver','Jake', 'Harry')
imaginary_sisters = ('Lucia','Emma','Sophia')
print(imaginary_brothers)
print(imaginary_sisters)
#3
imaginary_siblings = imaginary_brothers + imaginary_sisters
print(imaginary_siblings)
#4
print(f"I have {len(imaginary_siblings)} siblings")
#5
imaginary_parents = ('Steve', 'Felicia')
family_members = imaginary_siblings + imaginary_parents
#Exercises Level 2
#1
*siblings,father,mother = family_members
print(f"Siblings {siblings}")
print(f"Parents: {father}, {mother}")
#2
fruits = ('Apple','Orange')
vegetables = ('Cucumber','Potato')
animal_products = ('Beef', 'Chicken')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)
#3
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)
#4
food_stuff_lt = ['apple', 'banana', 'orange', 'carrot', 'potato', 'onion', 'milk', 'eggs', 'cheese']

mid = len(food_stuff_lt) // 2   
middle_item = food_stuff_lt[mid : mid + 1]
print(middle_item)
#5
print(f"First three: {food_stuff_lt[:3]}")
print(f"Last three: {food_stuff_lt[-3:]}")
#6
del food_stuff_tp
#7
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)

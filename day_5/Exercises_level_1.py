#Exercises: Level 1
'''#1
empty_list = []
#2
more_than_five = [1,2,3,4,5,6]
#3
length = len(more_than_five)
print(length)
#4
print(f"First item: {more_than_five[0]}")
if len(more_than_five) % 2 != 0:
    print(f"Middle item: {more_than_five[length//2]}")
else:
    print(f"Middle item: {(more_than_five[length//2 - 1 ] + more_than_five[length//2 ])/2}")
print(f"Last item: {more_than_five[-1]}")
#5
mixed_data_types = ['Paweł',18,1.75,'single', 'Poland']
#6
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
#7
print(it_companies)
#8
print(f"Number of companies: {len(it_companies)}")
#9
print(f"First company: {it_companies[0]}")
if len(it_companies) % 2 != 0:
    print(f"Middle company: {it_companies[length//2]}")
else:
    print(f"Middle company: {(it_companies[length//2 - 1 ] + it_companies[length//2 ])/2}")
print(f"Last company: {it_companies[-1]}")
#10
it_companies[2] = 'Meta'
print(it_companies)
#11
it_companies.append('Nvidia')
#12
it_companies.insert(length//2,'Tesla')
#13
it_companies[0] = it_companies[0].upper()
print(it_companies)
#14
it_companies = '#; '.join(it_companies)
print(it_companies)
#15
print('IBM#' in it_companies)
#16
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies = sorted(it_companies)
print(it_companies)
#17
it_companies = it_companies[::-1]
print(it_companies)'''
#18
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies = it_companies[:3]
print(it_companies)
#19
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies = it_companies[-3:]
print(it_companies)
#20
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
middle = len(it_companies) // 2
if len(it_companies) % 2 == 0:
    print(it_companies[middle-1:middle+1])
else:
    print(it_companies[middle:middle+1])
#21
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.pop(0)
#22
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
middle = len(it_companies) // 2
if len(it_companies) % 2 == 0:
    del it_companies[middle-1:middle+1]
else:
    del it_companies[middle:middle+1]
#23
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
it_companies.pop(-1)
print(it_companies)
#24
it_companies.clear()
print(it_companies)
#25
del it_companies
#26
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
front_end.extend(back_end)
print(front_end)
#27
full_stack = front_end.copy()
full_stack.insert(5,'Python')
full_stack.insert(5,'SQL')
print(full_stack)


courses = ['ba', 'bcom', 'bsc', 'ma', 'mcom', 'msc']
print(courses) 

print(type(courses))

print(courses[0])
print(courses[2])
print(courses[0:2])
print(courses[1:5]) 
print(courses[-1])
print(courses[-1:-5])

help(list) 
help(list.append)
help(courses.append)    
# Let's use append to append an element to our list.

courses.append('BE')
print(courses)
# To insert an element somewhere in the middle, say 3rd index

courses.insert(3, 'ME')           # i.e. insert requires position and value
print(courses)
# You can append another variable as well

c = 'B.Pharm'
courses.append(c)
print(courses)

help(courses.extend)
# The last 4 words are important in above definition - ELEMENTS FROM THE ITERABLE. ITERABLE in this case is thew new list that we are passing (see the first argument being passed to the function definiion)
# In other words, extend actually unpacks the other list and adds items to the original list instead of creating a nested list by simply inserting one list into the other

# Let's check
courses = ["Python", "Flask"]
new = ["HTML", "CSS"]

courses.extend(new)
print(courses)

# To remove last entry of list, use pop()

courses.pop()
print(courses)
countries = ['Russia', 'India', 'US', 'Japan', 'Germany', 'Italy', 'Zambia']
# Let's define a simple for loop

for item in countries:            # item could be changed by any other random name. 
  print(item)
  

for x in countries:             # x can be changed to any other word
  print(x)
  # Note that : is required at the end of for line. Also, the next code block needs to have 4 indentation (i.e. blank space). 
# Check the difference between these two examples

for x in countries:
  print(x)
print('Now I am outside the for loop')

print('-------------')

for x in countries:
  print(x)
  print('Now I am inside the for loop')
# Let's spice up the things little bit

for item in countries:
  print(item, len(item)) 


for item in countries:
  print(item, item.upper(), len(item))          # Let's capitalize as well

  
for item in countries:
  print(f'{item}, {item.upper()}, {len(item)}')  
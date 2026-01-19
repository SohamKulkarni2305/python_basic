company = {
  "name": "Tesla",              # this is called dictionary iteam. This dictionary has 3 items. 
  "founder": 'Elon Musk',
  "established": 2003
}
print(company)

print(type(company))

print(company['name'])

print(len(company))

company['name']='TESLAA'
print(company)
company['location'] = 'US'
print(company)

print("==========================")
print(company.get('name'))   # get() is predefined function for dict 
print(company.get('namee'))

print("==========================")
print(company.keys())
print(company.values())

print("==========================")
company['newkey'] = 'newval'
print(company.keys())
print(company.values())

print("==========================")
student = {
    'name' : 'John',
    'age' : 12,
    'class' : 7
}
print(student)
student.pop('class')    # use pop function and pass key
print(student)

print("==========================")
student = {
    'name' : 'John',
    'age' : 12,
    'class' : 7
}

print(student)

del student['class']     # syntax -> del dict_name['key']
print(student)

print("==========================")

new = dict({'name': 'Apple', 'year': 1975, 'founder': 'Steve Jobs and Steve Wozniak'})     # dict is special keyword, wrap your dictionary within dict()
print(new)
print(type(new))

print("==========================")
for item in new:              # this loops over only keys
  print(item)

print("==========================")
for item in new:              # this loops over only keys
  print(item, new[item])

print("==========================")
for item, val in new.items():
  print(item, val)

print("==========================")
for key in new.keys():
  print(key)

print("==========================")
for xyz in new.values():
  print(xyz)

print("==========================")
for key in sorted(new):     # sorted() sorts all keys alphabetically
  print(key)

print("==========================")
print("\n Nested Dictonary")
company = {
    'name': 'Apple',
    'year': 1975,
    'founders': {
        'first': 'Steve Jobs',
        'second': 'Steve Wozniak'
    }
    }
print(company)
print(company['founders'])
print(company['founders']['first'])

print("==========================")
for item, val in company.items():
  print(item, val)

print(type(company['founders']))
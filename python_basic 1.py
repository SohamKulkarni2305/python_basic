# Let's store a string (string = any kind of text) in a variable. In the following example, 'dummy' is a variable which holds some text data (string) 
dummy = "Hello world!"
print(dummy)

# Let's check the data type of variable 'dummy'
print(type(dummy))

# Let's explore other data type quickly before focusing our attention to strings
num = 3
another_num = 3.0
print(type(num))
print(type(another_num))

val = True
print(type(val))

# Let's just print the actual values 
print(num)
print(another_num)
print(val)

num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))

# You can carry out addition simply by +
res = num1 + num2
print(res)

# You can carry out arithmatic operations simpy by using arithmatic operations such as + - * / // %
print(num1-num2)
print(num1*num2)
print(num2 / num1)   # division sometimes may result in float
print(num2 // num1)  # this is called floor division i.e. the output is quotient without reminder
print(num2 % num1)   # this is called modulus i.e. the reminder after division

# Let's cross check data type of division
print(type(num2/num1))

# Just like integer, arithmatic operations can be applied on float
new1 = 2.1
new2 = 0.3
print(new1 + new2)
print(new1 - new2)

# Float and integer can be added to each other
fir = 3
sec = 0.1
print (fir + sec)

# Let's accept input from user
# input is a special function that allows user to type (and pass) user's own input
name = input('enter your name')   # once this is run, type anything in the box
print(name)
print(type(name))

# Now let's do some string operations on the passed string
text = input('Enter some text    ->')    # Pass any text
print(text.upper())
print(text.title())
print(text.find('e'))
print(text.count('e'))
print(text.replace('e','z'))
print(len(text))



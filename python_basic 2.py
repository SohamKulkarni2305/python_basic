# Let's first define two numbers in a variable and print them and their type
num1 = 3
num2 = 5
print(num1, num2)
print(type(num1), type(num2))

# You can carry out basic + - * /
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num2 / num1)   # division sometimes may result in float

# Other arithmatic operators - // % **
print(num2 // num1)  # this is called floor division i.e. the output is quotient without reminder i.e. discarding the numbers after decimal point
print(num2 % num1)   # this is called modulus i.e. the reminder after division
print(3 ** 2)        # exponent (^) ---> 3^2

# Some more examples of floor division 
print(9 // 3)
print(8 // 3)
print(7 // 3)
print(6 // 3)

# Some more examples of modulus
print(9 % 3)
print(8 % 3)
print(7 % 3)
print(6 % 3)

# Python supports BODMAS rule when multiple operators are in line
print(5 * 4 + 1)          # first multilpication will be executed
print(1 + 5 * 4)          # same as above first multilpication will be executed
print(5 * (4 + 1) )       # first brackets then rest 

# == checks whether left hand side and right hand side is equal
print(2 == 2)   # if LHS = RHS, output True else False
print(2 == 1)   # Here LHS is not equal to RHS

# Let's explore < > <= >=
print(3 != 2)
print(3 > 2)
print(3 < 2)
print(3 >= 3)
print(3 >= 2)
print(3 <= 2)

# += is a shortcut for add and assign 
num = 4
print(num)
num += 1   # is equivalent to num = num + 1
print(num) 

# -= is a shortcut for subtract and assign
m= 4
print(m)
m-= 1   # is equivalent to num = num - 1
print(m)

num = 4
num *= 2
print(num)

num = 4
num /= 2
print(num)

# Three cases of AND
print(True and True)
print(True and False)   # same as False and True
print(False & False)    # instead of and, you can use &
# In short, if any one is false then answer is false 

# Three cases of OR
print(True or True)   
print(True or False)
print(False | False)  
# In short, if any one is true then answer is true 

# not is opposite of something (bool)
print(not True)
print(not False)

# AND needs both conditions to be True
x = 5
print(x > 4 and x < 6)

# OR evaluates for atleast one true condition
x = 5
print(x > 3 or x < 4)  # if any one condition is true, answer is true

# NOt operater checks for opposite result
x = 5
print(not(x > 3 and x < 10))

# abs() function gives positive number
print(abs(-2))
print(abs(-2.1))

# round() function rounds off the digits after decimal point
print(round(3.45))
print(round(-3.95))

# round() function with precision
print(round(3.46, 1))   # round the number till 1 decimal place
print(round(3.46, 2))   # round the number till 2 decimal place
print(round(3.469, 1))   # round the number till 1 decimal place
print(round(3.469, 2))   # round the number till 2 decimal place

# Just like integer, arithmatic operations can be applied on float
new1 = 2.1
new2 = 0.3
print(new1 + new2)
print(new1 - new2)

# Float and integer can be added to each other
fir = 3  # int
sec = 0.1  # float
print (fir + sec)

# Type casting  i.e. converting string to int 
a = '2'
b = '3'
print(a, type(a))
print(b, type(b))
print('Addition = ', a+b)   # because this is string + string, the output will be simple concatenation of the digits i.e. output will be 23 instead of 5
print()                     # Leaves a blank space in output
a = int(a)
b = int(b)
print(a, type(a))       # here you'll get output as int
print(b, type(b))       # here you'll get output as int
print('Addition = ', a+b)

# Float to str
num = 2.0
print(type(num))
num = str(num)
print(type(num))

# str to bool
num = 'True'
print(type(num))
num = bool(num)
print(type(num))

# multiple if else => use elif
height = 176
if height < 140:
    print('too short')
elif height < 180:
    print('height is ok')
else:
    print('too tall')

# You can pass boolean value (True or False) to the condition in if. In that case, you don't need any logical operator like == or !=
is_subscribed = False
if is_subscribed:              # Read it like - if True do THIS else do THAT
    print('Thank you for the subscription! :)')  
else:
    print('Please subscribe :(')

x = 3
y = 4
if x < y and x + y > 5:
    print('both statements are true')
if x < y or x > y:
    print('one of the statement is true')
if x < y and not x + y < 5:
    print('both the statements must be true')

# Nested If
 
x = 7
if x > 10:
    print('x is greater than 10')
    if x > 20:
        print('x is greater than 20')
        if x > 30:
            print('x is greater than 30')
        else:
            print('x is smaller than 30')
    else:
        print('x is smaller than 20')
else:
    print('x is smaller than 10')

# To find out if inputted number is within the range of 3 to 10 
# if both conditions are True only then answer will be True else false

x = int(input("Enter any number within range 10: "))     # if you pass anything other than integer, it'll throw error. Because we are typecasting here itself
print(x >= 3 and x <= 10)  
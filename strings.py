#strings
'hello'
"this is also a sstring"
"I'm a dog"

#indexing strings
my_string = 'abcdefg'
print(my_string[-1])

#slicing strings
print(my_string[-3:-2])
text = "Hello, World!"
print('Am here:',text[0:5:-2])

#Basic string methods
#string.upper()
#string.lower()
#string.capitalize()
my_string = "hello world"
print(my_string.upper())
print(my_string.lower())
print('hello and welcome. today I will be you commentator'.capitalize())

#print formatting
#string.format()==fstrings
name = 'Jon Snow'
print('my name is {}'.format(name))
print('{},{} and {} are friends'.format('Jane','Jon','Igret'))



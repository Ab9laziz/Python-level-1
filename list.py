mylist=[1,2,3,'hello','a','b','c','d','e']
print(mylist[1::-2])

mystring = 'Python is awesome!'
print(mystring[0::-2])

mylist[3]=4
mylist[3]=5
print(mylist)
mylist.append('new item')
mylist.insert(0,'cudo cudo')
mylist.extend(['x','y','z'])
numbers=[3,2,1,4,5,7,6,8,10,9]
numbers.sort()
print(numbers)
matrix =[[1,2,3],[4,5,6],[7,8,9]]
g=(row[0] for row in matrix)
for x in g:
   print(x)
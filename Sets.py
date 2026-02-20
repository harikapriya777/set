Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}
a={3,5.6,"harika",5+9j,True,False}
print(a)
{False, True, (5+9j), 3, 5.6, 'harika'}
type(a)
<class 'set'>
b={7,9,5,6,7,9,3}
print(b)
{3, 5, 6, 7, 9}
type(b)
<class 'set'>


#add
a={4,5,6,7,8,9}
a.add(20)
a
{4, 5, 6, 7, 8, 9, 20}


#issubset()
a={2,3,4,5,6,7}
b={5,6,7}
b.issubset(a)
True
a.issubset(b)
False
a={4,5,6,7,8,9}
b={8,9,10,11}
a.issubset(b)
False
b.issubset(a)
False


#superset
a={3,4,5,6,7,8,9}
b={2,3,4,5,6}
a.superset(b)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    a.superset(b)
AttributeError: 'set' object has no attribute 'superset'. Did you mean: 'issuperset'?
a.issuperset(b)
False
a={1,2,3,4,5,6}
b={4,5,6}
a.issuperst(b)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    a.issuperst(b)
AttributeError: 'set' object has no attribute 'issuperst'. Did you mean: 'issuperset'?
a.issuperset(b)
True


#union()
a={3,4,5,6,7,8}
b={2,3,4,5,9}
a.union(b)
{2, 3, 4, 5, 6, 7, 8, 9}


#intersection - it prints same values in the two sets
a={4,5,6,7,8,9}
b={6,7,8,9,10,11}
a.intersection(b)
{8, 9, 6, 7}


#difference- it prints the different values between the two sets
a={2,3,4,5,6}
b={3,4,5,6,7,8}
a.difference(b)
{2}
b.differnce(a)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    b.differnce(a)
AttributeError: 'set' object has no attribute 'differnce'. Did you mean: 'difference'?
b.difference(a)
{8, 7}


#update
a={10,11,12,13,14}
b={11,12,13,14,15}
a.update(b)
a
{10, 11, 12, 13, 14, 15}
b.update(a)
b
{10, 11, 12, 13, 14, 15}


#difference_update()
a={4,5,6,7,8,9}
b={2,3,4,5,6,7,8,9,10}
a.difference_update(b)
a
set()
a={2,3,4,5,6,7}
b={1,5,7,9,11,12}
a.difference_update(b)
a
{2, 3, 4, 6}
a
{2, 3, 4, 6}
b.difference(a)
{1, 5, 7, 9, 11, 12}


#symmetric_difference - It will removes the same values
a={3,4,5,6,7,8,9}
b={1,2,3,8,9,10,11}
a.symmetric_difference(b)
{1, 2, 4, 5, 6, 7, 10, 11}
b.symmetric_difference(a)
{1, 2, 4, 5, 6, 7, 10, 11}
a
{3, 4, 5, 6, 7, 8, 9}


#Symmetric_difference_update - It will removes the same values and the output will be updated
a={1,3,5,7,9,11,13}
b={2,3,4,6,8,10,12}
a.symmetric_difference_update(b)
a
{1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
a
{1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b
{2, 3, 4, 6, 8, 10, 12}
b.symmetric_difference_update(a)
b
{1, 3, 5, 7, 9, 11, 13}


#intersection_update - it prints only the common values in the two sets and the output will be updated
a={7,8,9,10,11,12,13}
b={2,3,4,5,6,7,8,9}
a.intersection_update(b)
a
{8, 9, 7}
a
{8, 9, 7}
b.intersection_update(a)
b
{8, 9, 7}
b
{8, 9, 7}


#pop() _ it removes the first digit in the set
a={5,6,7,8,9,10}
a.pop()
5
a.pop(4)
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    a.pop(4)
TypeError: set.pop() takes no arguments (1 given)
a.remove(10)
a
{6, 7, 8, 9}
#here if we want to remove one particular digit then we can use remove()


#copy,clear,add
a={3,4,5,6,7}
a.copy()
{3, 4, 5, 6, 7}
a.clear()
a
set()
>>> b=set()
>>> b.add(60)
>>> b
{60}
>>> 
>>> 
>>> b.discard(60)
>>> b
set()
>>> 
>>> 
>>> #isdisjoint
>>> a={3,4,5,6,7}
>>> b={3,8,9}
>>> a.isdisjoint(b)
False
>>> a={1,2,3}
>>> b={6,7,8}
>>> a.isdisjoint(b)
True
>>> 
>>> 
>>> #len
>>> a={5,6,7,8}
>>> len(a)
4
>>> a.count(2)
Traceback (most recent call last):
  File "<pyshell#144>", line 1, in <module>
    a.count(2)
AttributeError: 'set' object has no attribute 'count'
>>> a.index(7)
Traceback (most recent call last):
  File "<pyshell#145>", line 1, in <module>
    a.index(7)
AttributeError: 'set' object has no attribute 'index'

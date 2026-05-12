Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}:
a={"name":"pooja","year":2026,"month":5}
print(a)
{'name': 'pooja', 'year': 2026, 'month': 5}
type(a)
<class 'dict'>

#colon is used to represent the dictonaries.
b={"name","python","year",2026}
print(b)
{'name', 'python', 2026, 'year'}
type(b)
<class 'set'>
a["name"]
'pooja'
a[2026]
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    a[2026]
KeyError: 2026
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['pooja', 2026, 5])
a.items()
dict_items([('name', 'pooja'), ('year', 2026), ('month', 5)])


a={"year":2026,"month":"may"}
a.update({"date":12})
a
{'year': 2026, 'month': 'may', 'date': 12}
a.update({"date":12},{"time":7})
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.update({"date":12},{"time":7})
TypeError: update expected at most 1 argument, got 2

a.update({"date":12,"time":7})
a
{'year': 2026, 'month': 'may', 'date': 12, 'time': 7}
{'year': 2026, 'month': 'may', 'date': 12, 'time': 7}
{'year': 2026, 'month': 'may', 'date': 12, 'time': 7}

a={"mobilenum":7890,"mailid":"mounika@gmail.com"}
a.setdefault("name","pooja")
'pooja'
a
{'mobilenum': 7890, 'mailid': 'mounika@gmail.com', 'name': 'pooja'}



{'mobilenum': 7890, 'mailid': 'mounika@gmail.com', 'name': 'pooja'}
{'mobilenum': 7890, 'mailid': 'mounika@gmail.com', 'name': 'pooja'}


a="mounika"
type(a)
<class 'str'>
a={"colour":"black","food":"biryani"}
a.get("colour")
'black'
a.copy()
{'colour': 'black', 'food': 'biryani'}
a.pop()
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("colour")
'black'
a
{'food': 'biryani'}
a.pop(0)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    a.pop(0)
KeyError: 0
>>> 
>>> 
>>> #in pop we must give always the complete thing we wanted to delete not the position number of dict.
>>> 
>>> a.popitem()
('food', 'biryani')
>>> a
{}
>>> a.clear()
>>> a
{}
>>> 

>>> 
>>> a={"name":"mounika","city":"vij","name":"mounika"}
>>> print(a)
{'name': 'mounika', 'city': 'vij'}
>>> a={"name":"mounika","city":"vij","name":"nihdhi"}
>>> print(a)
{'name': 'nihdhi', 'city': 'vij'}
>>> a={"name":"mounika","city":"vja","name1":"nidhi"}
>>> print(a)
{'name': 'mounika', 'city': 'vja', 'name1': 'nidhi'}
>>> 

>>> #It doesnt allow duplicate values,if the key naming changes it allows the same value (if same)
>>> #if not it doesnt allow both if theyre same.
>>> 
>>> a={"idnos":[10,20,30],"names":["mounika","nidhi","manoj"],"marks":[50,60,70]}
>>> print(a)
{'idnos': [10, 20, 30], 'names': ['mounika', 'nidhi', 'manoj'], 'marks': [50, 60, 70]}
>>> a.keys()
dict_keys(['idnos', 'names', 'marks'])
>>> a.items()
dict_items([('idnos', [10, 20, 30]), ('names', ['mounika', 'nidhi', 'manoj']), ('marks', [50, 60, 70])])
>>> a.values()
dict_values([[10, 20, 30], ['mounika', 'nidhi', 'manoj'], [50, 60, 70]])

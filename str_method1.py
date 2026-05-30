Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a = "virat"
len(a)
5
b = "ms dhoni"
len(b)
8
c = ""
len(c)
0
d = " "
len(d)
1
#count
a = " dhoni dhoni finishs off in his style"
a.count("dhoni")
2
a.count("o")
3
a.count(" ")
7
a.count("i")
6
#find str
a = "anaconda"
a.find("a")
0
a.find("c")
3
#finding the index value
a.find("b")
-1
#escape seq
#\n ,\t
a = "subject\npython\t35days"
a
'subject\npython\t35days'
print(a)
subject
python	35days
b = "name:rohit\njersery no:4\topener batsman"
print(b)
name:rohit
jersery no:4	opener batsman
#replace
a = "virat did a 100"
a.replace("virat","nitish")
'nitish did a 100'
b = "wait wait unit its ur turn"
a.replace("wait","stop",1)
'virat did a 100'
b.replace("wait","stop",1)
'stop wait unit its ur turn'
b.replace("wait","stop",2)
'stop stop unit its ur turn'
#uppercase
c = "nitish kumar reddy"
c.upper()
'NITISH KUMAR REDDY'
d = "SurYa"
d.lower()
'surya'
c.capitalize()#first letter cap
'Nitish kumar reddy'
c.title()
'Nitish Kumar Reddy'
#every word 1st letter
c.isupper()
False
c.islower()
True
c.isdigit()
False
c.isalpha()
False
e ="1234"
e.isdigit()
True
f=234
f.isdigit()
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    f.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
>>> f = "pythonfull"
>>> f.isalpha
<built-in method isalpha of str object at 0x0000025B7EE6BEB0>
>>> f.isalpha()
True
>>> g = "hardik33"
>>> g.is
SyntaxError: invalid syntax
>>> g.isalmun()
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    g.isalmun()
AttributeError: 'str' object has no attribute 'isalmun'. Did you mean: 'isalnum'?
>>> g.isalnum()
True
>>> g = "hardik@33"
>>> g.isalnum()
False
>>> #combo of num nd letter
>>> h = "tilak"
>>> h.startswith("t")
True
>>> h.startswith("g")
False
>>> h.endswith("g")
False
>>> h.endswith("k")
True
>>> #strip()
>>> #lstrip,rstrip
>>> i = "   abhisekh  "
>>> i.lstrip()
'abhisekh  '
>>> i.rstrip()
'   abhisekh'
>>> i.strip()
'abhisekh'
>>> #split
>>> a = "csk mi srh rcb"
>>> a.split()
['csk', 'mi', 'srh', 'rcb']
>>> a = "cskmisrhrcb"
>>> a.split()
['cskmisrhrcb']

Python 3.11.1 (tags/v3.11.1:a7a450f, Dec  6 2022, 19:58:39) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#opeartors
#arithmetic operators
a=4
b=8
print(a+b)
12
print(a-b)
-4
print(a*b)
32
print(a//b)
0
print(a/b)
0.5
print(a**b)
65536
print(a%b)
4
#assignment operators
a=5
b=4
b+=3
b
7
b-=5
b
2
b*=5
b
10
b//=5
b
2
b/=4
b
0.5
b**=5
b
0.03125
b%=4
b
0.03125
#comparison operators
a=4
b=10
a<b
True
a>
SyntaxError: incomplete input
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
#logical operators
a=4
b=6
a<=b and b>=a
True
a<b and b>a
True
a<=b or b>=a
True
a<b or b>a
True
a!=b or a==b
True
not True
False
>>> not False
True
>>> #identity operators
>>> a=6
>>> if type(a) is int:
...     print("it is true")
... 
...     
it is true
>>> c=5
>>> if type(c) is not int:
...     print(c)
... 
...     
>>> d="hi"
>>> if type(d) is str:
...     print("it is string")
... 
...     
it is string
>>> #membership operators
>>> a=2,3,4,5,6,7,8,9,10
>>> if 10 in a:
...     print(10)
... 
...     
10
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> b="c","java","python"
>>> if "c" in b:
...     print("true")
... 
...     
true

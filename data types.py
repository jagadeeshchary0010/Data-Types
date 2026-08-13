Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #data types
>>> a=10
>>> type(a)
<class 'int'>
>>> b=1.5
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d="python"
>>> type(d)
<class 'str'>
>>> e'''java'''
SyntaxError: invalid syntax
>>> e='''java'''
>>> type(e)
<class 'str'>
>>> f=4+5j
>>> type(f)
<class 'complex'>
>>> g+4j+5
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    g+4j+5
NameError: name 'g' is not defined
>>> g=5j+6
>>> type(g)
<class 'complex'>
>>> h=9j
>>> type(h)
<class 'complex'>
>>> m=True
>>> type(m)
<class 'bool'>
>>> n=False
>>> type(n)
<class 'bool'>
>>> p=true
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    p=true
NameError: name 'true' is not defined. Did you mean: 'True'?

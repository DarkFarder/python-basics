'''
数据类型：python中的字面量对应的类型
常见的有：字符串：str  整数：int  浮点数:float  布尔值:bool
注意：变量本身没有类型，只有字面量数据才有类型
type(x):查看x的数据类型
int整数类型
float浮点类型
boolean布尔类型
string字符串类型

注意：在Python代码中，我们可以通过type（ ）函数来判断和获取变量的数据类型
'''
#1.查看字面量类型
print(type('你好'))
print(type(10))
print(type(3.14))
print(type(True))
#2.type()查看变量的类型，本质查看的是变量记录的数据的类型
a=10
print(a)
print(type(a))

b=9.88
print(b)
print(type(b))

c=False
print(c)
print(type(c))

d='Hello python!'
print(d)
print(type(d))

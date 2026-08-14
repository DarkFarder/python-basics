""""
字面量：就是程序中被写出来的固定的值
举例："你好"，'你好'，10 3.14 True False
注意：python中的单引号和双引号功能是一样的，都经常用于包裹字符串.
"""
#需求：打印一个字符串
print("你好")
print('你好')
#需求：打印一个整数
print(10)
print(type(10))
#需求：打印一个浮点数
print(3.14)
#需求：打印一个布尔值
print(True)
print(False)
"""
变量的定义与语法
变量名=变量的值
上述格式解释：把=后面的变量值赋值给=前面的变量名
在python中，可以使用print（ ）函数来实现对变量的引用!
"""
name =('Tom')
age =23
address=('北京市昌平区')
print(name)
print(age)
print(address)
print(name,age,address,sep=',',end=';')


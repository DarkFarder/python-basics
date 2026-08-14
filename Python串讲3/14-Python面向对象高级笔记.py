"""
1.对象属性
在python中，任何对象都应该由两部分组成：属性+方法

属性即是特征
比如：人的姓名，年龄，身高，体重都是对象的属性
     车的品牌，型号，颜色都是对象的属性

2.对象属性添加与获取
基本语法：    对象名.属性=属性值
p1=Person() p1.name='老王'
            p1.age=23
            p1.address='北京市昌平区'

3._init_()魔术方法
思考：人的姓名,年龄等信息都是与生俱来的属性，可不可以在生产过程中就赋予这些属性呢？
答：可以，使用_init_()方法，其作用：实例化对象时，连带其中的参数，会一并传给_init_函数自动并执行它。
#1.定义一个类
class Person:
    def __init__(self,name,age):
    #赋予name属性，age属性给实例化对象本身
    #set实例化对象属性=参数
        self.name=name
        self.age=age
#2.实例化对象并传入初始化属性值
p1=Person('孙悟空‘，500）
#3.调用p1对象自身属性name和age
print(p1.name)
print(p1.age)

4._call_()魔术方法
当一个类的实例被'调用时',就会自动触发这个方法。“调用”一个类的实例就是使用小括号()操作符
简单来说，_call_()魔术方法的作用就是把实例化对象当作函数去使用

class Adder(object)：
    def_init_(self,value=0):
      self.data=value
    def_call_(self,x):
      return self.data+x
add=Adder()
print(add(1))
print(add(2))

5.Python中类的继承
比如：生物=>动物=>哺乳动物=>灵长类动物=>人类=>黄种人
6.继承的基本语法
class B(object):
  pass
class A(B):
  pass
a=A()
a.B中的所有共性
a.B中的所有方法
7.重写
拓展特性让子类继承父类的所有公共属性和方法，但是如果仅仅是为了继承公共属性和方法，继承就没有实际意义了
应该是在继承以后，子类应该有一些自己的属性和方法。
#什么是重写？
重写也叫做覆盖，就是当子类与父类名字相同时，从父类继承下来的子类成员会重新定义
8.super()强制调用父类属性和方法
super():调用父类属性或方法，我们只需要使用super().属性或方法名()就可以完成调用了
9.__str__()方法:返回打印对象的内容
   class Person(object):
    def __init__(self,name,age):
        self.name=name
        self.age=age
     def__str__(self):
        return self.name
        return f'姓名:{self.name},年龄:{self.age}'
s1=Person()
#默认打印对象打印的是内存地址,如果有str方法,打印的就是方法返回的字符串
print(s1)
"""
class Person(object):
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f'姓名:{self.name},年龄:{self.age},{self.study()}'
    def __del__(self):#对象执行完的时候自动调用删除 (了解)
        print(f'{self.name}对象被删除了')
    def study(self):
        print('好好学习,天天向上')
s1=Person(name='张三',age=23)
s2=Person('李四',24)
#默认打印对象的时候打印的是内存地址,如果有str方法,打印的就是方法返回的字符串
print(s1)#自动调用__str__()方法
print(s2)#自动调用__str__()方法
print(s1.name)
s1.study()
print(s2.name)
s2.study()
#默认最后一行代码执行完,GC垃圾回收器,就会自动删除对象,自动调用__del__()方法
#1.定义Person类
class Person(object):
    def __init__(self,name,age):
        #self就代表对象自己,谁调用当前方法,self就是谁!!!
        self.name=name
        self.age=age
p1=Person('孙悟空',500)
print(p1.name)
print(p1.age)
p2=Person('猪八戒',300)
print(p2.name)
print(p2.age)

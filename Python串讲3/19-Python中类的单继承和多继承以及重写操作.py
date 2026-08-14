class Person(object):
    def __init__ (self,name,age):
        self.name=name
        self.age=age
    def speak(self):
        print('i can speak Chinese!')
class Student(Person):
    pass

s1=Student('Rose',23)
print(s1.name)
print(s1.age)
s1.speak()
print('==================')
#单继承(重写操作)
class Animal(object):
    def __init__ (self,name):
        self.name=name
    def eat(self):
        print(f'{self.name} can eat')
    def sound(self):
        print(f'{self.name} can make a sound')

class Dog(Animal):
    def sound(self):
        print(f'{self.name} can make a wang wang wang')
class Cat(Animal):
    def sound(self):
        print(f'{self.name} can make a miao miao miao')
a=Animal('动物')
dog=Dog('旺财')
cat=Cat('小七')
dog.eat()
dog.sound()
cat.eat()
cat.sound()

#多继承
class Father(object):
    def skill(self):
        print("生活中各种技能")
class HM(object):
    def skill(self):
        print('AI大模型的技能')
class Student(Father,HM):
    def skill(self):
        #如果子类想调用父类同名方法
        #super().skill() #只找第一个父类的
        #父类名.skill() #灵活
        Father().skill()
        HM().skill()

s1=Student()
s1.skill()#如果两个父类方法重名,默认调用第一个父类的
#具体查找顺序
print(Student.mro())
print(Student.__mro__)

#多继承
class Father(object):
    def skill1(self):
        print("生活中各种技能")
class HM(object):
    def skill2(self):
        print('AI大模型的技能')
class Student(Father,HM):
    pass

s1=Student()
s1.skill1()
s1.skill2()
print(Student.mro())
print(Student.__mro__)







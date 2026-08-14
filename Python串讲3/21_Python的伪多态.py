"""
什么是伪多态?同一种事物,做相同的事情,表现出来的不同状态,这就是多态
	举例:  猫和狗,都能叫,但是声音不同
真正的多态有三大特性
	有继承
	有重写
	有父类引用指向子类对象
python是动态类型(鸭子类型),所以python的多态是伪多态,不满足三大特性,也能实现多态
"""
#1.先定义类
class Animal(object):
    def __init__ (self,name):
        self.name=name
    def eat(self):
        print(f'{self.name} can eat')
    def sound(self):
        print(f'{self.name} can make a sound')

class Dog():
    def __init__(self, name):
        self.name = name
    def sound(self):
        print(f'{self.name} can make a wang wang wang')
class Cat():
    def __init__(self, name):
        self.name = name
    def sound(self):
        print(f'{self.name} can make a miao miao miao')
# TODO 定义公共的API,传入动物类型对象,调用叫方法,实现多态
def animal_sound(animal:Animal):#Python只能警告,不能限制
    animal.sound()
#2.再根据类创建的对象,把对象传入到animal_sound方法中
dog=Dog('旺财')
animal_sound(dog)
cat=Cat('小七')
animal_sound(cat)
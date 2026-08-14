#1.定义学生类
class Student(object):
      #2.在__init__()魔术方法中,完成 属性(当前体重)的初始化
      #场景1:无参数
      def __init__ (self):
          self.current_weight=100#单位:kg
     #场景2:有参数
     #def __init__(self,weight):
     #    self.weight=weight

     #3.定义函数,表示每执行一次跑步,体重减少0.5kg
      def run(self):
           self.current_weight=self.current_weight-0.5
           #打印当前体重
           print(f'当前体重为:{self.current_weight}kg!')
     #4.定义函数,表示:大吃大喝,执行一次,体重增加2kg
      def eat(self):
         self.current_weight=self.current_weight+2
         #打印当前体重
         print(f'当前体重为{self.current_weight}kg!')
s1=Student()
s1.run()
s1.eat()
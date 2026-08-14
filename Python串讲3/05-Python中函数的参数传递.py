"""
位置传参:实参和形参的顺序和位置都要一致
关键字传参:实参和形参的个数必须一致,顺序无所谓
默认传参:定义函数的时候提前设置好默认值,如果用户没传参就用默认的,如果用户传参了,就用新传入的参数
可变传参:
    *args:以元组的形式接受位置参数
    **kwargs:以字典的形式接受关键字参数
"""


# 1.先定义函数
def show1(name,age,weight):
    print(f'姓名:{name},年龄:{age}岁,体重:{weight}kg')
#默认参数
def show2(name='张三',age=18,weight=66):
    print(f'姓名:{name},年龄:{age}岁,体重:{weight}kg')
#可变参数
def show3(*args):
    print(args,type(args))
def show4(**kwargs):
    print(kwargs,type(kwargs))
# 2.再调用函数
if __name__ == '__main__':
    #位置传参
    show1('张三','18','66')
    #关键字传参
    show1(age=18,name='张三',weight=66)
    #默认传参
    show2()
    show2(name='李四')
    show2(name='李四',age=22,weight=99)
    #可变参数
    show3(1,2,3)
    show4(a=1,b=2,c=3)
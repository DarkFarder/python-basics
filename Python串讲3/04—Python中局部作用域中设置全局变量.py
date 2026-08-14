#全局变量
#定义一个函数
def func():

    #引入global关键字，作用：在局部作用域中声明全局变量
     global num
     num=100
     print(num)
if __name__ =="__main__":
    num=10
#调用func()函数
    func()
#在全局作用域访问
    print(num)



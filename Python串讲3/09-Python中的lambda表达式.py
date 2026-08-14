#定义一个普通函数
def func1():
    return 100

result = func1()
print(result)

def greet1():
    return 10
print(greet1())
#使用lambda表达式
func2=lambda:100
print(func2)
#直接打印lambda表达式，输出的是此lambda的内存地址
print(func2())
#必须在函数后面加一个()才可以立即运行，含义就是在内存中找到函数所在的内存地址并立即执行这个函数



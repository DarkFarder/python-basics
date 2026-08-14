'''
在Python代码中，我们可以通过input()函数接收外部设备的输入
注意：在接受到的任何数据都是字符串类型
输入函数使用格式：变量=input（提示词）
   上述格式解释：
          1.先把提示词展示到控制台
          2.input()等待并接受用户的输入内容
          3.把接收到的内容赋值给左边的变量
'''
#需求：依次接受用户录入的用户名，年龄，身高
name=input('请输入您的姓名：')
age=input("请您输入年龄：")
height=input("请您输入身高：")
# 注意：input()默认接收的都是字符串类型
print('您输入的内容是:',name,age,height)
print('你输入的内容类型：',type(name),type(age),type(height))
#格式化输出
# 方式1:占位符方式%s给自符号占位，%d给数字占位，%f给浮点数占位
print("您输入的名字是:%s,年龄是：%s,身高是：%s"%(name,age,height))
print("您输入的名字是：%s,年龄是：%d,身高是:%f"%(name,int(age),float(height)))
print(type(name),type(age),type(height))
# 方式2:format方式(推荐)
print(f"您输入的名字是：{name},{age},{height}")





password = input('请输入您的银行卡密码:')

num1=int(input('请输入一个整数：'))
print(type(num1))

num2=float(input('请输入一个浮点数：'))
print(num2)
print(type(num2))






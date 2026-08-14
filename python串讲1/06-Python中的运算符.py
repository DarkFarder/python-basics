'''
算术运算符：+加法
-减法
*乘法
/除法,返回数据类型为float浮点类型
//整除法，返回数据类型为int整数类型
**幂指数，如2的3次方，2**3
%取模（求余运算）
赋值运算符：=
复合赋值运算符：+=，-=，*=，/=，//=，%=，**=
比较运算符：==,!=,>,>=,<,<=
逻辑运算符：and,or,not
'''
# 算术运算符：+加法
print(10+3)#13
# -减法
print(10-3)#7
# *乘法
print(10*3)#30
# /除法,返回数据类型为float浮点类型
print(10/3)#3.33...
# //整除法，返回数据类型为int整数类型
print(10//3)#3
# **幂指数，如2的3次方，2**3
print(10**3)#1000
# %取模（求余运算）
print(10%3)#1
# 赋值运算符：=
a=10
print(a)
# 复合赋值运算符：+=，-=，*=，/=，//=，%=，**=
a+=3#a=a+3
print(a)#13
a-=3#a=a-3
print(a)
a*=3#a=a*3
print(a)#30
a/=3#a=a/3
print(a)#10.0
a//=3#a=a//3
print(a)#3
a%=3#a=a%3
print(a)#0.0
a**=3#a=a**3
print(a)#0.0
# 比较运算符：==,!=,>,>=,<,<=
print(10==3)
print(10!=3)
print(10>=3)
print(10<=3)
print(10>3)
print(10<3)
# 逻辑运算符：and,or,not
print(False and False)#有False则False
print(False or True)#y有True则True
print(not True)#取反


num1=10
num2=4

print(num1+num2)
print(num1-num2)
print(num1*num2)
print(num1/num2)
print(type(num1/num2))#返回类型为Float浮点类型
print(num1//num2)#返回类型为Int整数类型
print(num1**num2)#返回9的4次方
print(num1%num2)
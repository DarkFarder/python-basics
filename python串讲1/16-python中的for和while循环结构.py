"""
for循环的作用：让代码重复高效的执行
基本语法：for 临时容量 in 数据容器(常用range)，循环满足条件时执行的代码
普及一个概念：数据容器
所谓的数据容器就是在一个容器中，可以同时保存多份数据。=>字符串，列表，元组，字典，集合。
for主要作用就是实现对容器的遍历（把里面的元素一个一个打印出来）

While循环格式如下：
While 条件：
    (循环体)
注意：条件如果恒成立就是死循环
"""
for i in 'itheima':
    print(i)
    print(type(i))

# 需求1:循环依次打印1-5
for i in range(1,6,1):
    print(i)

j=1
while j<=6:
    print(j)
    j=j+1

# 需求2:循环依次打印1，3，5
for i in range(1,6,2):
    print(i)

j=1
while j<6:
    print(j)
    j+=2


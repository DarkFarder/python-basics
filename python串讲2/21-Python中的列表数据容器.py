"""
#列表:用中括号[],元素是任意类型,支持重复
#列表是可变类型
#列表支持索引
一，List列表增删改查
#创建一个列表
num_list=[1,2,3,4,5]
#访问列表中的值
second_num=num_list[1]
#更新列表
print("number_list before:"+str(num_list))
number_list[1]=30
print("number_list after:"+str(num_list))
#删除列表元素
print("mixed_list befor delet:"+str(mixed_list))
del mixed_list[2]
print("mixed_list after delet:"+str(mixed_list))
如何定义一个列表？ 基本语法：列表名称=[元素1，元素2，元素3]
每一个列表中的元素都有一个与之对应的索引下标
基本语法：列表名称=[元素1，元素2，元素3]
                 0       1     2
列表名称[索引下标]

增加元素=> 列表名称.append(新元素)
删除元素=>del 列表名称[索引下标]
更新元素=>列表名称[索引]=更新后的值
查询元素=>列表名称[索引下标]或者通过for循环实现遍历操作
"""
from unicodedata import name
#1.定义空列表
list1=[]
print(list1,type(list1))
list1=list()
print(list1,type(list1))
#2.定义非空列表
list2=['你好',10,3.14,True]
print(list2,type(list2))
#虽然列表可以存储任意类型,但是建议存储同类型
name_list=['张三','李四','王五']
print(name_list,type(name_list))
for i in name_list:
    print(i)
age_list=[18,23,25]
#列表支持嵌套
big_list=[name_list,age_list]
print(big_list,type(big_list))
#3.列表的索引
list1=[10,20,30]
print(list1[0])
print(list1[1])
print(list1[2])
#4.1列表的查询操作
names=['张三','李四','王五','赵六']
#需求:获取列表的长度
print(len(names))
#需求:获取张三的个数
print(names.count('张三'))
#需求:判断张三是否在列表中
print('张三' in names)
#需求:获取张三在列表中的索引位置
print(names.index('张三'))




list1=[10,20,30]
print(list1[0])
print(list1[1])
print(list1[2])

#for循环实现列表遍历操作
for i in list1:
    print(i)
#1.定义两个列表
list1=[1,2,3]
list2=[4,5,6]

#2.获取列表长度
print(len(list1))
print(len(list2))

#3.使用+运算符实现列表合并
print(list1+list2)

#4.使用*运算符实现列表元素的复制操作
print(list1*2)

#5.in关键字·判断元素是否出现在列表中
print(3 in list1)

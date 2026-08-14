"""
集合:用大括号{}   注意:空的{}代表空字典,不是空集合
集合是可变类型
注意:集合的每个元素只能是不可变类型,不支持重复

集合几乎和列表一样,不同的是不支持索引,不支持重复
"""

#定义一个空集合
set1=set()
print(set1,type(set1))
# 注意:空的{}代表空字典,不是空集合
#定义一个有数据的集合
set2={1,2,6,8,10}
print(set2)
print(type(set2))
#
set2.add(12)
print(set2)
#.定义非空列表
set3={'你好',10,3.14,True}
print(set3,type(set3))
#集合是没有索引的,而且不支持重复
names={'张三','李四','王五','赵六','张三'}
print(names)

#需求:获取列表的长度
print(len(names))

#需求:获取张三的个数
#print(names.count('张三')) #报错!!!
# 集合中没有count(),因为集合无重

#需求:判断张三是否在列表中
print('张三' in names)

#需求:获取张三在列表中的索引位置
#print(names.index('张三')) #报错!!

#TODO集合典型应用
#无序且天生去重
set3={1,2,6,8,10,2,8,6}
print(set3)
#需求:要求把列表中的重复内容去重
num_list=[10,10,20,10,30,40,60,50]
new_num_list=list(set(num_list))
print(new_num_list,type(new_num_list))

set4={1,2,3,4,5}
set5={4,5,6,7,8}

#交集
print(set4 & set5)
#并集
print(set4 | set5)
#并集去重
print(set4 ^ set5)
#差集
print(set4-set5)
print(set5-set4)

# TODO 集合里面的元素只能是不可变类型
num_set={'你好',10,3.14,(1,2,3)}
print(num_list,type(num_list))
# num_set1={'你好',10,3.14,[1,2,3],{1,10,3}}
# print(num_set1,type(num_set1))#报错


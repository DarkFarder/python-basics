"""
元组:用小括号(),元素是任意类型,支持重复
元组是不可变类型!!!不支持增删改操作
支持索引:
       正索引：从0开始，从左到右依次递增
       负索引：从-1开始，从右到左依次递减
元组几乎和列表一样,唯一不同的是不支持修改
"""
#元组不支持删改更新操作
#定义空元组
t1=()
print(t1,type(t1))

#定义一个单元素的元组
tuple1=('你好',)
print(type(tuple1))


#定义一个多元素的元组
tuple2=('你好',10,3.14,True)
print(tuple2)

#通过索引下标实现对元组中元素的访问
print(tuple2[1])
print(tuple2[2])
print(tuple2[0])

#使用for循环实现对元组的遍历操作
for i in tuple2:
    print(i)


name_tuple=('张三','李四','王五')
print(name_tuple,type(name_tuple))
for i in name_tuple:
    print(i)
age_tuple=(18,23,25)
#元组支持嵌套
big_tuple=(name_tuple,age_tuple)
print(big_tuple,type(big_tuple))
#3.元组的索引
tuple1=(10,20,30)
print(tuple1[0])
print(tuple1[1])
print(tuple1[2])
#4.1列表的查询操作
names=('张三','李四','王五','赵六')
#需求:获取列表的长度
print(len(names))
#需求:获取张三的个数
print(names.count('张三'))
#需求:判断张三是否在列表中
print('张三' in names)
#需求:获取张三在列表中的索引位置
print(names.index('张三'))
print(type(names))

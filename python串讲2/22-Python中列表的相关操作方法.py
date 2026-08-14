#列表操作包含以下函数
#1.len(list):列表元素个数
#2.max(list):返回列表元素最大值
#3.min(list):返回列表元素最小值
#4.list(seq):将元组转换为列表
#列表操作包含以下方法
#1.list.append(obj):在列表最末尾添加新的对象
#2.list.count(obj):统计某个元素在列表中出现的次数
#3.list.extend(seq):在列表末尾一次性追加另一个序列中的多个值（用新列表扩展原来的列表）
#4.list.remove(obj):移除列表中某个值的第一个匹配项
#5.list.revers():反向列表中的元素
#6.list.sort([func]):对原列表进行排序

#4.2列表的增删改
names=[]
#需求:添加'张三'和'李四',append()一次追加一个
names.append('张三')
names.append('李四')
print(names)
#需求:把'熊大'插入到第一个位置,insert()插入
names.insert(0,'熊大')
print(names)
#需求:添加'王五'和'赵六',extend()一次追加多个
names.extend(['王五','赵六'])
print(names)
#需求:把'王五'修改为'老五'
names[3]='老五'
print(names)
#删除元素
del names[2]
print(names)
#remove()删除指定元素
names.remove("老五")
print(names)
#pop()根据索引位置删除对应元素
names.pop(0)
print(names)
#clear()清空所有元素
names.clear()
print(names)
#定义一个列表，使用reverse方法实现对应其翻转操作
list3=[10,20,30]
list3.reverse()
print(list3)
#使用sort()方法实现对列表元素的排序
list3.sort()
print(list3)
list3.sort(reverse=True)
print(list3)


#1.定义一个列表
list1=[1,2,3]
print(len(list1))
#2.获取列表中元素的最大值和最小值
print(max(list1))
print(min(list1))
#3.定义一个元组
tuple1=(1,2,3)
list2=list(tuple1)
print(type(list2))



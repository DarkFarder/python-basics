"""
字符串：用引号包裹，元素是字符，任意类型都可以转换为字符串
字符串支持索引
       正索引：从0开始，从左到右依次递增
       负索引：从-1开始，从右到左依次递减
"""
# 1.定义空字符串
s1=''
print(type(s1))
s1=""""""
print(type(s1))
s1=''''''
print(type(s1))
# 定义非空字符串
s2="你好"
print(type(s2))
s2='你好'
print(type(s2))
s2="""你好"""
print(type(s2))
s2='''你好'''
print(type(s2))
print('=================')
# 3.字符串的索引
# 正索引：0 1 2 3 4
# 负索引：-4 -3 -2 -1
name='黑马程序员'
# 需求：获取第一个字符串
print(name[0])
print(name[-5])
# 需求：获取最后一个字符
print(name[4])
print(name[-1])
# 4.字符串的功能函数
#4.1查询相关的函数
# 注意：字符串功能特别多，这里只介绍常用的
text="黑马程序员是传智教育旗下的线下教育品牌"
# 需求：统计text钟字符的总个数
print(len(text))
# 需求：统计text中“教育”出现的次数
print(text.count("教育"))
# 判断text中是否包含“教学”和“教育”
print(('教育') in text )
print(('教学') in text )
# 需求：查询text中‘教’出现的正索引位置
print(text.index('教'))#从左往右
print(text.rindex('教'))#从右往左
# 注意：index和rindex弊端是如果查找的内容不存在就报错
# print(text.txt.index('五'))#从左往右#报错
# print(text.txt.rindex('五'))#从右往左#报错
print(text.find('教'))#从左往右
print(text.rfind('教'))#从右往左
# 注意：find和rfind好处是如果查找的内容不存在就返回-1
print(text.find('五'))#-1
print(text.rfind('五'))#-1
print('==============')
# 4.2其它函数
#split()：根据指定符号切割字符串，返回列表
student='张三,18,狂野AI4期'
student1=student.split(',')
print(student1)
#join()：把容器(列表)中的元素用指定分割符连接成字符串
student2='-'.join(student1)
print(student2)
#upper():所有字母转大写
print('abcdABC'.upper())
#lower():所有字母转小写
print('abcdABC'.lower())

#startswith(x):判断是否已x开头
print('陈成玮'.startswith('陈'))
print('陈成玮'.startswith('玮'))
#endswith(x):判断是否已x结尾
print('陈成玮'.endswith('玮'))
print('陈成玮'.endswith('陈'))

#replace():替换
print('你TMD的'.replace('TMD','***'))
print('  张三  ')
print('  张三  '.replace('  ',''))

#strip():去除两端空白
print('  张三  '.rstrip())
#strip去除两端空白,rstrip去除右侧空白,lstrip去除左侧空白
"""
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
list1=[10,20,30]
print(list1[0])
print(list1[1])
print(list1[2])

#增加元素
list1.append(40)
print(list1)


#删除元素
del list1[3]
print(list1)
#更新元素
list1[2]=40
print(list1)

#for循环实现列表遍历操作
for i in list1:
    print(i)


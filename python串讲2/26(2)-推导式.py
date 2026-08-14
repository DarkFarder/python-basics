"""
推导式:就是python中生成列表,集合,字典,生成器快捷方式,数据容器必须是元素可变类型
"""
from math import log2

# 需求:准备一个列表,里面存储1-10
l1=[i for i in range(1,11)]
print(l1)
# 需求:准备一个列表,里面存储1-10的偶数
l2=[i for i in range(1,11) if i%2==0]
print(l2)
# 需求:准备一个集合,里面存储1-10
s1=(i for i in range(1,11))
print(s1)
# 需求:准备一个集合,里面存储1-10的偶数
s2=(i for i in range(1,11) if i%2==0)
print(s2)
# 需求:准备一个字典,里面存储1-10
d1={i:i for i in range(1,11)}
print(d1)
# 需求:准备一个字典,里面存储1-10的偶数
d2={i:i for i in range(1,11) if i%2==0}
print(d2)
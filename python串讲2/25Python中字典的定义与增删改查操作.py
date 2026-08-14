"""
字典:用大括号{},每个元素都是键值对 k:v
注意:字典的键不能重复,所以键只能是不可变类型,但是值可以是任意类型

字典不支持索引!!!但是可以根据键key找value值
"""
#定义一个空字典
dict1={}
print(dict1,type(dict1))
d1=dict()
print(d1,type(d1))
#定义有数据的字典
# 注意:字典的key如果重复,那么后面的值会覆盖前面的值,本质是一个修改操作
dict2={'tittle':'python','price':'9.98','publish':'heima'}
print(dict2)

#字典的新增与更新操作
dict2['price']='6.68'
print(dict2)

#字典的删除操作
del dict2['publish']
print(dict2)

#使用clear()方法实现字典的清除操作
dict2.clear()
print(dict2)

# 字典的嵌套
stu_score={
    "张三":{"语文":88,"数学":99},
    "李四":{"语文":88,"数学":99},
    "王五":{"语文":88,"数学":99}
}
print(stu_score)
#通过key获取字典元素值
print(stu_score["张三"])
print(stu_score['张三']['语文'])
print(stu_score.get("张三"))
print(stu_score.get("张三").get("语文"))

# 字典的查询操作
# 需求:获取stu_score元素个数
print(len(stu_score))
#需求:判断张三是否在字典中
print("张三" in stu_score)

# 字典的增删改操作
stu_dict={}
print(stu_dict)
# 增 如果key不存在就是增
stu_dict["张三"]=28
print(stu_dict)
# 改 如果key存在 就是修改
stu_dict["张三"]=18
stu_dict["李四"]=18
stu_dict["王五"]=18
print(stu_dict)
# 删 del 字典[]
del stu_dict['张三']
print(stu_dict)
# 删 pop()
stu_dict.pop('李四')
print(stu_dict)
# 删 clear()
stu_dict.clear()
print(stu_dict)

score={"语文":88,"数学":99,"英语":100}
# 需求:查询所有学科
print(score.keys(),type(score.keys()))
# 需求:查询所有成绩
print(score.values(),type(score.values()))
# 需求:查询所有键值对
print(score.items(),type(score.items()))






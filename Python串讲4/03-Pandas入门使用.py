#1.导包
import pandas as pd
#2.创建pandas对象
#此处咱们用最简单的方式创建:把裂变转换为pandas对象
#2.1 创建Series对象(类似一列)
my_list1=[10,20,30,40]
s1=pd.Series(my_list1,name='nums')
print(s1,type(s1))
#2.2创建Dataframe对象(类似表格)
my_list2=[10,20,30,40]
df1=pd.DataFrame(my_list2,columns=['nums'])
print(df1,type(df1))

my_list3=[[10,20],[30,40],[50,60],[70,80]]
df2=pd.DataFrame(my_list3,columns=['nums','nums2'])
print(df2,type(df2))

my_list4=[[10,20,30,40],[50,60,70,80]]
df3=pd.DataFrame(my_list4,columns=['nums','nums2','nums3','nums4'])
print(df3,type(df3))
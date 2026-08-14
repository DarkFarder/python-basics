#需求:把当前目录下的text.txt读取到程序中,打印内容
#方式1:原始方式,必须手动关闭,否则浪费资源
#打开文件
f=open('模块和包/text.txt', mode='r', encoding='utf8')
#读写文件
data=f.read()
print(data)
#关闭文件
f.close()

#方式2:with方式(推荐),自动关闭,无需手动
with open('模块和包/text.txt', mode='r', encoding='utf8') as f:
    #读文件
    data=f.read()
    print(data)

#需求:当前目录中的文件,图片,视频,音频等做个备份
"""
r:读取文件,w:覆盖写数据到文本文件,a:追加写数据到文本文件
rb:二进制读取文件,wb:二进制覆盖写数据到文本文件,ab:二进制追加写数据到文本文件 推荐

"""
#方式1:原始方式,必须手动关闭,否则浪费资源
#打开文件
f_in=open('模块和包/text.txt', mode='r', encoding='utf8')
f_out=open('模块和包/text[备份1].txt', mode='w', encoding='utf8')
#读写文件
data=f_in.read()
f_out.write(data)
#关闭文件
f_out.close()
f_in.close()
#方式2:with方式(推荐),自动关闭,无需手动
with open('模块和包/text.txt', mode='r', encoding='utf8') as f_in:
    with open('模块和包/text[备份2].txt', mode='w', encoding='utf8') as f_out:
    #读文件
       data=f_in.read()
       f_out.write(data)
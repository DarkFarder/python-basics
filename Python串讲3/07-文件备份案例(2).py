f_in=open('模块和包/fm.jpg', mode='rb')
f_out=open('模块和包/fm[备份1].jpg', mode='wb')
data=f_in.read()
f_out.write(data)
f_in.close()
f_out.close()

with open('模块和包/fm.jpg', mode='rb') as f_in:
    with open('模块和包/fm[备份2].jpg', mode='wb') as f_out:
        data=f_in.read()
        f_out.write(data)
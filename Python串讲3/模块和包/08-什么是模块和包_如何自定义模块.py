"""模块"""
"""
标识符命名规则:
    组成: 只能有字母,数字,下划线,汉字
    注意: 不能以数字开头,不能是关键字,严格区分大小写,不建议用汉字
模块:符合标识符命名规则的py文件,就是python模块
模块的好处:模块能够被倒入重复使用
如何自定义模块?符合标识符命名规则的py文件,里面定义的函数就能被远程调用
"""
#导包方式1:import方式
import python包.my_module2
python包.my_module2.show()
#导包方式2:from
from python包.my_module2 import show
show()
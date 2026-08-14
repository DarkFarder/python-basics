"""
猜数字游戏规则
1，系统随机生成1-10之间的一个数字
2.一共三次机会
3，输入不同的数字，然后与系统生成的数字进行判断
有三种情况
1，猜对了
2，猜大了
3，猜小了
"""
#1，导入随机模块，生成一个随机数

from random import randint
ran_num = randint(1,10)
for i in range(3):
    user_num=int(input('请输入您猜的数字：'))
    if 1<=user_num<=10:
      if user_num==ran_num:
        print('恭喜您猜对了！')
        break
      elif user_num>ran_num:
        print('抱歉，您猜大了！')
      else:
        print('抱歉，您猜小了！')
    else:
      print('数字不符合要求，请输入1-10之间的数字')

import random
ran_num = random.randint(1,100)
print(f'只有内部人员知道的底数{ran_num}')
while True:
    guess_num=int(input("请您输入你要猜的数字(1-100):"))
    if 0<guess_num<=100:
        print('数字符合要求')
        if guess_num<ran_num:
            print('抱歉，您猜的数字小了！')
        elif guess_num>ran_num:
            print('抱歉，您猜的数字大了')
        else:
            print('恭喜您，猜对了')
            break

    else:
        print("数字不符合要求")



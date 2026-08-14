"""
break 作用：立刻结束break所在的循环
continue：用来结束本次循环，紧接着执行下一次循环
"""
for i in range(1,6):
    if i==4:
        print('发现吃不动了！')
        break
    print(f'正在吃第{i}个苹果!')
for i in range(1,6):
    if i==3:
        print('发现有虫子，不吃这个了！')
        continue
    print(f'正在吃第{i}个苹果')
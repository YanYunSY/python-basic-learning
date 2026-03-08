#!/usr/bin/env python
# coding: utf-8

# In[2]:


# 引入numpy并命名为np，行尾为注释
import numpy as np
# 用numpy创建一维数组（0-9），arange(x)生成0到x-1的整数序列
seq = np.arange(10)
seq  # 输出数组，查看结果


# In[3]:


import numpy as np
seq = np.arange(10)
seq


# In[5]:


3 + 5
2.0 / 3
(3 + 5) * 2.0 / 3


# In[7]:


# 基本加减乘除
3 + 5  # 加法，结果8
2.0 / 3  # 除法（Python3中/始终返回浮点数，Python2中/整数相除取整）
(3 + 5) * 2.0 / 3  # 结合括号，优先级运算
#只会输出最后一段代码的运行结果

#代码大多是无print()的纯表达式 / 变量（如3+5、seq、l[0]），如果直接把多段代码写在同一个单元格，就只会输出最后一个的结果。
print(3 + 5)
print(2.0 / 3)
print((3 + 5) * 2.0 / 3)


# In[8]:


for i in np.arange(10):
    print('my name')

for i in np.arange(10):
    print("I am at step ",i)

for step in np.arange(10):
    print("I am at step ",step)


# In[9]:


count = 0
while count < 9:
    print('The count is ',count)
    count = count + 1


# In[10]:


i = 1
while i < 10:
    i += 1  
    if i % 2 > 0: 
        continue
    print(i)


# In[11]:


#打印0-9中的奇数
for i in np.arange(10):
    if i % 2:
        print(i)


# In[12]:


# 定义列表（同类型/混合类型，中括号标识不变）
l = [1, 2, 3, 4, 5]
m = ['a', 'b', 5, 'c', 6, 7]

# 按索引查询（索引从0开始，规则不变）
print(l[0])

# 切片：取索引1到3的元素（左闭右开：1<=索引<4）
print(m[1:4])

# 列表合并
print(l + m)

# 末尾添加元素
l.append(4)
print(l)

# 修改指定索引的元素
print(l[1])  # 先查看原索引值
l[1] = 'two'
print(l[1])  # 查看修改后的值


# In[13]:


# 定义字典（键值对，大括号标识不变）
ages = {'Ana': 24, 'John': 20, 'Li': 27, 'Ivan': 40, 'Tali':33}
print(ages)
print(type(ages))

# 按key查询值
print(ages['Li'])

# 添加新的键值对
ages['Juan'] = 73
print(ages)

# 创建空字典并逐步添加键值对
newdict = {}
newdict['key1'] = 1
newdict['key2'] = 2
print(newdict)


# In[14]:


def run_simple_loop():
    for i in np.arange(10):
        print(i)
    return None  # 可省略，Python3默认返回None

# 调用函数
run_simple_loop()


# In[15]:


def run_simple_loopX(x):
    for i in np.arange(x):
        print(i)

# 调用函数（传入不同参数）
run_simple_loopX(3)
run_simple_loopX(2)

# 测试变量接收返回值（无返回值，结果为None）
a = np.arange(10)
b = run_simple_loopX(3)
print(b)
# run_simple_loopX(3)的打印结果
# 0
# 1
# 2
# run_simple_loopX(2)的打印结果
# 0
# 1
# b = run_simple_loopX(3)的打印结果
# 0
# 1
# 2
# print(b)的打印结果
# None


# In[16]:


def run_simple_loopXout(x):
    """
    Print out the values of a sequence of certain length
    Arguments:
        x : int
            Length of the sequence to be printed out
    Returns:
        seq : np.array
            Sequence of values printed out
    """
    seq = np.arange(x)
    for i in seq:
        print(i)
    return seq

# 查看函数注释（JupyterLab中运行，二选一）
get_ipython().run_line_magic('pinfo', 'run_simple_loopXout')
help(run_simple_loopXout)


# In[ ]:





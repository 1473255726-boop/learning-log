#单行注释以#开头就行了
#多行注释， 使用三引号
"""
世纪时多行字符串， 但未赋值时被视为注释
"""

###引号的规则
#用于定义字符串
s1 = '单引号字符串'      # 可包含双引号
s2 = "双引号字符串"      # 可包含单引号
s3 = '''三单引号字符串'''  # 支持多行
s4 = """三双引号字符串"""  # 支持多行
#同类型引号需要转义
text = 'It\'s Python'  # 使用反斜杠转义
text2 = "Don't worry"   # 推荐方式
#原始字符串前加r或R忽略转义字符
path = r"C:\Users\Name"  # 反斜杠不会被转义
#多行字符串
poem = """
Roses are red,
Violets are blue,
Python is awesome!
"""

###多行语句
#当语句过长时
##使用反斜杠\（显示换行）
total = 1 + 2 + 3 + \
    4 + 3
#隐式换行 在括号（在方括号，圆括号，花括号）内自动换行
months = ['一月', '二月', '三月',
          '四月']
def calculate_total(a, b, c,
                    d, e):
    return a + b + c + d + e
#print输出
print("hello, world!")
print(42)
name = "alice"
age = 3
print("age", "name")
#格式化输出
###f-string                                     推荐使用f-string,因为%格式化太老了而且还是学着C语言的模式
print(f"{name} is {age} years old.")
#format()方法
print("{} is {} years old".format(name, age))
#百分号格式化
print("%s is %d years old" % (name, age))
#控制分隔符和结尾
print("python", "java",)#用逗号分隔
print("loading...", end="")#不换行输出

import math
print(math.sqrt(16))
import math as m
print(m.pi)
from math import sqrt,pi
print(sqrt(16))
print(pi)
####################相对导入
"""
模块：一个 .py的文件
包：一个文件夹 里面放了一个空的_init_.py(告诉python这是一个包）
import:把别的文件里的东西借过来用
"""
import math
print(math.sqrt(16))
from math import sqrt
print(sqrt(16))
import numpy as np
print(np.array([1,2]))











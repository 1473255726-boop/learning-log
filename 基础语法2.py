"""
加法 +
减法 -
乘法 *
除法 / （右斜杠） 14 / 5 == 3.75
整除 // 15 // 4 == 3
取模 % 15 % 4 == 3  a % b  =  a - (a // b) * b
幂运算 ** 2 ** 3 ==8
"""
from operator import truediv
from symtable import Function

###特殊用法
#字符串重复
print("hi" * 3)
#负数取模
print(-10 % 3) #向下取整 -10 // 3 = -4 #如果除数是正数就可以先用正数就行取余，然后用3减去余数

###比较运算符
"""
等于 ==
不等于 ！=
大于 >
小于 <
大于等于 >=
小于等于 <=
"""

###进阶用法
#对象身份比较（非值比较）
a = [1,2]
b = a
c =[2,3]
print(a is b)
print(a is c)
#成员检测
print(2 in [1, 2, 3])

###逻辑运算符
"""
逻辑和 and (都为真则位真）
逻辑或 or (一个为真则为真）
逻辑非 not (not true 结果为false）
"""

###短路特性
def check():
    print("Function called")
    return True
# or 短路: 第一个为true则不执行第二个
False or check()# 输出“function called”并返回为true
# and 短路：第一个为False时不执行第二个
False and check()#直接返回False 不输出
##实际应用
age = 25
is_student = False
#检查是否符合优惠条件
if age < 18 or (age >= 60 and not is_student):
    print("享受优惠")

###赋值运算符
#用于给变量赋值，支持复合运算
#运算符 等价于 示例
# = 直接赋值 x = 10
# +=   x = x + y   x += 5(x = 15)
# -=   x = x - y   x -= 3(x = 7)
# *=   x = x * y   x *= 2(x = 20)
# /=   x = x / y   x /= 4(x = 2.5)    真除法，结果一定是 float
# //=  x = x // y  x //= 3(x = 3)     是向下取整（floor），不是“去掉小数
# %=   x = x % y   x %= 4(x = 2)      余数的符号跟“除数”走
# **=  x = x ** y  x **=3(x = 1000)   是幂

###链式赋值
a = b = c = 1  #所有变量指向同一整数对象
print(a, b, c)
#解包赋值
x, y, z = 1, 2, 3 #多个变量同时赋值
a, b = b, a #交换变量值（无须临时变量）

###符号优先级
#python遵循特定优先规则，括号（）可以强制改变顺序
#优先级  运算符类型  运算符(从高到低）
"""
1       括号       （）
2       幂运算      **
3       一元运算符   +x, -x, ~x, not x
4       乘除取模     *, /, //, %
5       加减        +, -
6       位移        <<, >>
7       比较        <, <=, >, >=, ==, !=, is, is not, in, not in,
8       逻辑与      and
9       逻辑或      or 
10      赋值        =, +=, -=, *=, 等
"""
#优先级示例
result = 3 + 4 * 2 ** 2 #相当于 3 + （4 *（2 ** 2)) = 19
print(result)
#使用括号明确顺序
result = (3 + 4) * 2 ** 2    #相当于7 * 4 = 28
print(result)

###记忆技巧
"""
先记PEMDAS(括号, 指数,乘除, 加减,)
逻辑运算符and优先级高于or not优先级高于and
比较运算符优先级高于逻辑运算符但低于算数运算符）
"""

###综合应用示例
#计算折扣率
price = 100
discount_rate = 0.2
is_member = True
#应用运算符优先级原则
final_price = price * (1 - discount_rate) if is_member else price
print(f"最终价格：{final_price}")   #输出80.0
#复杂条件判断
age = 25
has_ticket = True
can_enter = (age >= 18 or has_ticket) and not (age < 13 and not has_ticket)
                                               # not (A and B) 的正确展开是“非 A 或 非 B”
print(f"是否可以进入：{can_enter}")  #输出True



###    == 比较值；is 比较对象身份，即是否同一个对象
a = [1, 2]
b = [1, 2]
c = a

print("a == b:", a == b)   # True   内容一样
print("a is b:", a is b)   # False  两个不同的列表
print("a == c:", a == c)   # True
print("a is c:", a is c)   # True   就是同一个对象

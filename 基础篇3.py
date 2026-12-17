####Number
# 1 整数（int)
a = 10   #10进制
b = 0b1010  #二进制数, 值为 10
c = 0o12    #八进制，值为10
d = 0xA     #十六进制，值为10
# 2 浮点数（float)
x = 3.14
y = 1.23e-4 #科学计数法, 0.000123
# 3 复数（complex)
z = 2 + 3j # 实部为2，虚部为3
print(z.real) #2.0
print(z.imag) #3.0
#（数字运算示例）
# 基本运算
print(5 + 3)
print(5 - 3)
print(5 * 3)
print(5 / 3)   #结果为浮点数1.666...
print(5 // 3)
print(5 % 3)
print(5 ** 3)
#内置数学函数
import math
print(abs(-5))
print(round(3.1315926, 2))
print(math.sqrt(16))
print(math.pi)
####字符串类型
# 字符串创建
s1 = 'hello'
s2 = "world"
s3 = '''
多行字符串'''
s4 = """
也是多行字符串"""
#字符串索引与切片
s = "python"
print(s[0])
print(s[-1])
print(s[1:4])
print(s[:3])
print(s[3:])
print(s[::2])
print(s[::-1])
#常用字符串方法
s = " python programming "
print(s.upper())
print(s.lower())
print(s.strip()) #去除首尾空格
print(s.split())
print("-".join(["a","b","c"]))
print("pro" in s)
print(s.find("pro"))
print(s.replace("python","java"))
#字符串格式化
#f-string
name = "alice"
age = 20
print(f"my name is {name} ,I'm{age} years old.")
#format
print("hello,{}! your score is {}".format("Bob",90))
#格式化
print("pi is approximately %.2f" % 3.14159)
#tuple(元组）
t1 = (1,2,3)
t2 = 1,2,3
t3 = (5,)
t4 = tuple([1,2,3])
print(t4)








# 宣告
# input 0 output 0
def test():
    print("..................")
def f1(x):
    return x*x+x+1
def f2(x,y):
    return(x*x+y*y+1)

def f3(begin,end):
    total = 0
    for i in range(begin,end+1):
        total+=i
    return total

def operation1(x,y):
        mul = x*y
        add = x+y
        minus=x-y
        div= x/y
        return[mul,add,minus,div]

def operation2(x,y):
        mul = x*y
        add = x+y
        minus=x-y
        div= x/y
        return mul,add,minus,div
##################################
#使用
test()
test()
num1=f1(2)
print(f"num1={num1}")
num2=f2(3,2)
print(f"num2={num2}")

num3=f3(1,10)
print(f"num2={num3}")

list_num=operation1(4,2)
for value in list_num:
    print(value)

num_mul,num_add,num_minus,num_div=operation2(4,2)
print(f"mul={num_mul}")
print(f"add ={num_add}")
print(f"minus={num_minus}")
print(f"div= {num_div}")

list_num1=operation1(4,2)
print(f"mul1={list_num1[0]}")
print(f"add1={list_num1[1]}")
print(f"minus1=={list_num1[2]}")
print(f"div1={list_num1[3]}")
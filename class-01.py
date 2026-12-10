# 類別 == 藍圖 == 紅豆餅的模子
# 物件 == 房子 == 車子 == 紅豆餅
class MyClass():
    def __init__(self):     # 建構方法
        self.text = "ABC"   # 屬性
    def clear(self):    # 方法
        self.text=""
        
A = MyClass()   # 由類別建立物件(房子、車子、紅豆餅)
# 取值
print(f"text={A.text}")
# 修改
A.text="DEF"
print(f"text={A.text}")
A.clear()
print(f"text={A.text}")
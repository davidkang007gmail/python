def c2f(a):
    return a*1.8+32 


a = int(input("請輸入攝氏溫度："))
b =c2f(a)
print(f"華氏溫度為：{b:01f} 度")
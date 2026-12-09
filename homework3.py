option = input("要轉換 (1)公尺->英呎 (2)公斤->英磅 : ")

if option == "1":
    meter = float(input("請輸入欲轉換的數字: "))
    feet = meter * 3.280839895
    print(f"{meter:.6f}公尺 = {feet:.6f}英呎")
elif option == "2":
    kg = float(input("請輸入欲轉換的數字: "))
    pound = kg * 2.2046226218
    print(f"{kg:.6f}公斤 = {pound:.6f}英磅")
else:
    print("無此選項")
       

try:
    num1 = int(input("請輸入第一個數字 : "))
    num2 = int(input("請輸入第二個數字 : "))
    r = num1 % num2
except KeyboardInterrupt:
    print("使用者中斷程式!")
except ZeroDivisionError:
    print("除數不可為0 !")
except ValueError:
    print("輸入發生非數值的錯誤!")
except Exceptionas as e:
    print(f"發生{e}的錯誤!")
else:
    print(f"ans={r}")
finally:
    print("一定會執行的錯誤!")
    
    # 3 4
    # 3.2
    # abc
    # 3 0
    # ctrl+C
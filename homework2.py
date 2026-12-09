height = input("請輸入身高(cm): ")
weight = input("請輸入體重(kg): ")
print(f"身高: {height}, 體重: {weight}")

bmi = int(weight) / (int(height) / 100) ** 2
if bmi < 18.5: 
    result="屬體重過輕"
elif bmi < 24:
    result="屬體重正常"
elif bmi < 27:
    result="屬體重過重"
elif bmi < 30:
    result="屬輕度肥胖"
elif bmi < 35:
    result="屬中度肥胖"
elif bmi >= 35:
    result="屬重度肥胖"
else:
    result="輸入錯誤"
       
print(f"BMI: {bmi:.2f} . {result}")
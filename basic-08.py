ch = input("請輸入國文成績: ")
en = input("請輸入英文成績: ")
math = input("請輸入數學成績: ")
print(f"國文成績: {ch}, 英文成績: {en}, 數學成績: {math}")
# print(type(ch))
sum = int(ch) + int(en) + int(math)
avg = sum / 3
print(f"總分: {sum}, 平均: {avg:.3f}")
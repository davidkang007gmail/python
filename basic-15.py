print(".......1........")
for num in range(1,11):
    if (num==6):
        break   #結束這層迴圈
    print(num)

print(".......2........")
for num in range(1,11):
    if ((num==6) or (num==3)):
        continue    #跳過這一次迴圈，繼續下一次
    print(num)
    
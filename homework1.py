up = input("請輸入上底長度: ")
down = input("請輸入下底長度: ")
length = input("請輸入高度: ")
print(f"上底長度: {up}, 下底長度: {down}, 高度: {length}")

area = (int(up) + int(down)) * int(length) / 2
print(f"梯形面積為: {area:.2f}")
def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    if n % 5 == 0:
            return False
        i = 3
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def main():
    a = int(input("請輸入起始數字："))
    b = int(input("請輸入結束數字："))

    # 若使用者輸入順序相反，自動對調
    if a > b:
        a, b = b, a

    primes = [n for n in range(a, b + 1) if is_prime(n)]

    if primes:
        print(f"{a} 到 {b} 之間的質數共 {len(primes)} 個：")
        print(primes)
    else:
        print(f"{a} 到 {b} 之間沒有質數。")


if __name__ == "__main__":
    main()1
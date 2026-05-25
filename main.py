amount = int(input("Enter the amount : "))

ways = 0

coins = [300,1000,500]

for three in range(amount // 300 + 1):
    for one in range(amount // 1000 + 1):
        for five in range(amount // 500 + 1):
            total = (three * 300) + (one * 1000) + (five * 500)
            if total == amount:
             ways += 1

print("Number of ways = ", ways)
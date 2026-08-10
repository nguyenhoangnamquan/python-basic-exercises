count = 0
def collatz(n):
    global count
    if n == 1:
        count = count + 1
        print(f"Con đường {count} là : {int(n)}")
    elif n % 2 == 0:
        count = count + 1
        print(f"Con đường {count} là: {int(n)} / 2 = {int(n/2)}")
        return collatz(n/2)
    else:
        count = count + 1
        print(f"Con đường {count} là: (3 * {int(n)} + 1) / 2 = {int((3*n+1)/2)}")
        return collatz ((3*n+1)/2)
collatz (5323)
print(f"Tổng số bước đếm là: {count}")

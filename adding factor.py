
while True:
    n = int(input())

    if n == -1:
        break

    total = 0
    arr = []

    for i in range(1, n):
        if n % i == 0:
            total += i
            arr.append(i)

    if total == n:
        print(f"{n} = ", end="")
        print(" + ".join(map(str, arr)))
    else:
        print(f"{n} is NOT perfect.")

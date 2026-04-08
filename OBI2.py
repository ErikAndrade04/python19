n = int(input())
r = int(input())
p = int(input())

total = n
novos = n

for dia in range(10000000):
    if total >= p: 
        print(dia)
        break

        novos *= r
        total += novas
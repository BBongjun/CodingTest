N = int(input())

shirt_list = list(map(int, input().split()))
T, P = map(int, input().split())


min_shirt = sum((x+T-1) // T for x in shirt_list)
max_pencil = N // P
one_pencil = N % P

print(min_shirt)
print(max_pencil, one_pencil)
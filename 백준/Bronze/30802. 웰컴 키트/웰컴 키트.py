N = int(input())

shirt_list = list(map(int, input().split()))
T, P = map(int, input().split())


# 0일때 예외처리 고려X해서 틀렸음
# 주문 0이면 1로 처리되는 경우 존재함
# min_shirt = sum(map(lambda x: x//T + 1, shirt_list))
min_shirt = sum((x+T-1) // T for x in shirt_list)
max_pencil = N // P
one_pencil = N % P

print(min_shirt)
print(max_pencil, one_pencil)
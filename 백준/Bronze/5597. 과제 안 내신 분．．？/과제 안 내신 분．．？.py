ans = [False]*31
for _ in range(28):
    submit = int(input())
    ans[submit] = True

for i in range(1,31):
    if not ans[i]:
        print(i)


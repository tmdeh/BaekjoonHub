bowl = list(input())

if len(bowl)==1:
    print(0)

# 그릇
answer = 10

for i in range(1, len(bowl)):
    if bowl[i] == bowl[i-1]:
        answer += 5
    else:
        answer += 10

print(answer)
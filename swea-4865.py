# 4865. [S/W 문제해결 기본] 3일차 - 글자수
T = int(input())

for tc in range(1, T+1):
    str1 = input()
    str2 = input()
    answer = []

    for c in str1:
        answer.append(str2.count(c))

    print(f'#{tc}', max(answer))
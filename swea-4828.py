# 4828. [S/W 문제해결 기본] 1일차 - min max
T = int(input())

for tc in range(1,T+1):

    N = int(input())
    a = list(map(int,input().split(" ")))
    ans = max(a) - min(a)
    print(f'#{tc} {ans}')
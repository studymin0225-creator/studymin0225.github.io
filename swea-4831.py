# 4831. [S/W 문제해결 기본] 1일차 - 전기버스
T = int(input())

for tc in range(1, T + 1):
    K,N,M = map(int,input().split(' '))
    busstop = [0] + list(map(int,input().split(' '))) + [N]

    cnt = start = 0

    for i in range(M + 2):
        if busstop[i] - busstop[i - 1] > K:
            cnt = 0
            break
        if busstop[i] - start > K:
            start = busstop[i-1]
            cnt += 1

    print(f'#{tc} {cnt}')
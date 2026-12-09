# 4861. [S/W 문제해결 기본] 3일차 - 회문
T = int(input())

for tc in range(1, T+1):
    N, M = map(int,input().split())
    array = [list(input()) for _ in range(N)]
    ans = ""

    for i in range(N):
        for j in range(N - M + 1):
            word = "".join(array[i][j : j + M])
            if word == word[::-1]:
                ans = word

        for j in range(N):
            for i in range(N - M + 1):
                word = "".join(array[i + k][j] for k in range(M))
                if word == word[::-1]:
                    ans = word

    print(f'#{tc}', ans)
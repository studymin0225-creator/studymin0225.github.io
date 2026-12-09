# 4861. [S/W 문제해결 기본] 3일차 - 회문
T = int(input())

for tc in range(1, T+1):
    N, M = map(int,input().split())
    grid_10x10 = [list(input()) for _ in range(N)]
    ans = ""

    for col in range(N):
        for row in range(N - M + 1):
            word = "".join(grid_10x10[col][row : row + M])
            if word == word[::-1]:
                ans = word

        for row in range(N):
            for col in range(N - M + 1):
                word = "".join(grid_10x10[col + k][row] for k in range(M))
                if word == word[::-1]:
                    ans = word

    print(f'#{tc}', ans)
# 4836. [S/W 문제해결 기본] 2일차 - 색칠하기
T = int(input())
for tc in range(1,T+1):
    N = int(input())
    grid_list = [[0 for j in range(10)] for i in range(10)]
    purple_cell_count = 0

    for n in range(N):
        r1,c1,r2,c2,color = map(int,input().split())

        for c in range(c1,c2 + 1):
            for r in range(r1,r2 + 1):
                grid_list[c][r] += color

                if grid_list[c][r] == 3:
                    purple_cell_count += 1

    print(f'#{tc} {purple_cell_count}')
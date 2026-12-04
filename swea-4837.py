# 4837. [S/W 문제해결 기본] 2일차 - 부분집합의 합
T = int(input())

for tc in range(1, T+1):
    twelve_element_set = list(i for i in range(1,13))
    element_cnt,element_total = map(int,input().split())
    subset_cnt = 0

    for i in range(1 << len(twelve_element_set)):
        cnt = 0
        total = 0
        for j in range(len(twelve_element_set)):
            if i & (1 << j):
                cnt += 1
                total += twelve_element_set[j]
        if cnt == element_cnt and total == element_total:
            subset_cnt += 1
        
    print(f'#{tc} {subset_cnt}')
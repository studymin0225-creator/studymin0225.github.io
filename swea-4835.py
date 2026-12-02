T = int(input())

for tc in range(1, T+1):
    n_arrsize, m_sum = map(int,input().split())
    v_arr = list(map(int, input().split()))

    max_sum = 0
    min_sum = float('inf')

    for i in range(n_arrsize - m_sum + 1):
        sum = 0

        for j in range(m_sum):
            sum += v_arr[i+j]
        
        if sum > max_sum:
            max_sum = sum
        
        if sum < min_sum:
            min_sum = sum

    print(f'#{tc} {max_sum - min_sum}')
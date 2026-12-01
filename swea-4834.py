#  4834. [S/W 문제해결 기본] 1일차 - 숫자 카드
T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    card = input().strip()
    
    mc = 0
    mn = 0
    for c in range(10):
        cnt = card.count(str(c))
        
        if cnt >= mc:
            mc = cnt
            mn = c

    print(f'#{tc} {mn} {mc}')
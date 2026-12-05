# 4839. [S/W 문제해결 기본] 2일차 - 이진탐색
def binary_search(allpage, target_page):
    start = 1
    end = allpage
    result = 0
    while start <= end:
        mid = (start + end) // 2
        result += 1

        if mid == target_page:
            return result
        elif mid < target_page:
            start = mid
        else:
            end = mid
    return result

T = int(input())
for tc in range(1, T + 1):
    allpage, target_page_number_a, target_page_number_b = map(int,input().split())

    A = binary_search(allpage,target_page_number_a)
    B = binary_search(allpage,target_page_number_b)
    
    if A < B:
        print(f"#{tc} A")
    elif A > B:
        print(f"#{tc} B")
    else:
        print(f"#{tc} 0")
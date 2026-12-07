# 4843. [S/W 문제해결 기본] 2일차 - 특별한 정렬
def special_sorted(array):
    left = 0
    right = len(array) - 1
    ans_array = []
    while left <= right:
        if left == right:
            ans_array.append(array[left])
            break
        ans_array.append(array[left])
        ans_array.append(array[right])
        left += 1
        right -= 1
    
    return ans_array

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    array = list(map(int,input().split()))
    sorted_array = sorted(array, reverse= True)
    
    print(f'#{tc}', *special_sorted(sorted_array)[:10])
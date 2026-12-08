# 4864. [S/W 문제해결 기본] 3일차 - 문자열 비교
T = int(input())

for tc in range(1, T+1):
    str1 = input()
    str2 = input()

    ans = str2.count(str1)
    print(f'#{tc} {ans}')
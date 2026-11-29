# 6243. 파이썬 프로그래밍 기초 파이썬의 기본 응용
# 문자열 5
word = input().split(" ")
lst = []
for i in word:
    if i not in lst:
        lst.append(i)
print(",".join(sorted(lst)))
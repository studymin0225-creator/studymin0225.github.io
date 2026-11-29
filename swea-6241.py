# 6241. 파이썬 프로그래밍 기초 파이썬의 기본 응용
# 문자열 3
address = input().split("/")
del address[1]
print(f'protocol: {address[0].replace(":", "")}')
print(f'host: {address[1]}')
print(f'others: {address[2]}')
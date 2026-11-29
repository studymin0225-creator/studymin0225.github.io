word = input()

if word == word[::-1]:
    print(word[::-1])
    print("입력하신 단어는 회문(Palindrome)입니다.")

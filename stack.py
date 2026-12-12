# 데이터의 삽입과 삭제가 각각 다른 끝에서 이루어지는 자료구조
# 선형 구조, 선입선출(FIFO, First-In First-Out)
from array import array


class Queue():
    '''
    큐를 클래스로 구현
    enqueue, dequeue, isempty, peek 구현 완료
    '''
    def __init__(self):
        self.queue = array('i',[])

    def enqueue(self,n):
        self.queue.append(n)

    def dequeue(self):
        if len(self.queue) == 0:
            return -1
        else:
            return self.queue.pop(0)

    def isempty(self):
        return len(self.queue) == 0
    
    def peek(self):
        if len(self.queue) == 0:
            return -1
        else:
            return self.queue[0]

    def viewqueue(self):
        return list(self.queue)

q = Queue()

print(q.__doc__) # 클래스의 대한 설명 추가

q.enqueue(1)
q.enqueue(2)
q.enqueue(3)

print(q.viewqueue()) # 큐 삽입 구현

q.dequeue()
print(q.viewqueue()) # 큐 제거 구현

print(q.isempty()) # 큐가 공백인지 확인 구현

print(q.peek()) # 큐의 맨 앞에 있는 데이터 확인

q.dequeue()
q.dequeue()
print(q.isempty()) # 큐에 들어있는 데이터가 0이면 True를 반환
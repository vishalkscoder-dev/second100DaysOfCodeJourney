import subprocess
subprocess.run('cls', shell=True)

from collections import deque

class MyStack:

    def __init__(self):
        self.queue1 = deque()
        self.queue2 = deque()

    def push(self, x):
        self.queue2.append(x)

        while self.queue1:
            self.queue2.append(self.queue1.popleft())

        self.queue1, self.queue2 = self.queue2, self.queue1

    def pop(self):
        return self.queue1.popleft()
        
    def top(self):
        return self.queue1[0]
        
    def empty(self):
        return len(self.queue1) == 0

obj1 = MyStack()

obj1.push(10)
obj1.push(20)
obj1.push(30)

print(obj1.pop())
print(obj1.pop())
print(obj1.pop())

# print(obj1.top())

print(obj1.empty())
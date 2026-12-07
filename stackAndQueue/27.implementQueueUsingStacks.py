import subprocess
subprocess.run('cls',shell=True)

class myQueue:
    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self,x):
        self.stack1.append(x)
        print(self.stack1)

    def pop(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())
                print(self.stack2)

        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2[-1]

    def empty(self):
        return not self.stack2 and not self.stack1

obj = myQueue()

obj.push(1)
obj.push(2)
obj.push(3)

print(obj.pop())
obj.pop()
obj.pop()

# print(obj.peek())

print(obj.empty())







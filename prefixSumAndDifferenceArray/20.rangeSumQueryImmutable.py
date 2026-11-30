import subprocess
subprocess.run('cls', shell=True)

class NumArray:
    def __init__(self, nums):
        self.prefix = []
        total = 0

        for num in nums:
            total += num
            self.prefix.append(total)

    def rangeSumQuery(self, left, right):
        if left == 0:
            return self.prefix[right]

        else:
            return self.prefix[right] - self.prefix[left - 1]

nums = [1,6,3,8,3]
obj1 = NumArray(nums)

print(obj1.rangeSumQuery(1,4))





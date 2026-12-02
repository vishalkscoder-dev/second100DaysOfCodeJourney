import subprocess
subprocess.run('cls',shell=True)

def middleIndex(nums):
    leftSum = 0
    totalSum = sum(nums)
    pivot = 0

    while pivot < len(nums):
        rightSum = totalSum - leftSum - nums[pivot]

        if leftSum == rightSum:
            return pivot

        leftSum += nums[pivot]
        pivot += 1

    return -1

nums = [2,3,-1,8,4]
print(middleIndex(nums))
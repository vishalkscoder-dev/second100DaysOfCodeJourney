import subprocess
subprocess.run('cls', shell=True)

def pivotIndex(nums):
    leftSum = 0
    totalSum = sum(nums)

    for i in range(len(nums)):
        rightSum = totalSum - leftSum - nums[i]

        if leftSum == rightSum:
            return i

        leftSum += nums[i]

    return -1

nums = [1,7,3,6,5,6]
print(pivotIndex(nums))
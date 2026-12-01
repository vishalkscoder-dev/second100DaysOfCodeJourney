import subprocess
subprocess.run('cls', shell=True)

def contiguousArray(nums):
    maxLength = 0
    prefixSum = 0

    mp = {0:-1}
    
    for i in range(len(nums)):
        if nums[i] == 0:
            prefixSum -= 1
        else:
            prefixSum += 1

        if prefixSum in mp:
            length = i - mp[prefixSum]

            maxLength = max(length,maxLength)
        else:
            mp[prefixSum] = i

    return maxLength

nums = [0,1,1,1,1,1,0,0,0]
print(contiguousArray(nums))
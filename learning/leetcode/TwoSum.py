nums = [6, 10, 2, 33, 4, 5, 6 ]
target = 35
def twosum(nums,target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return seen[complement], i
        seen[num] = i

    return None

print(twosum(nums,target))


def twosum(nums,target):
    for i in range(len(nums) - 1):
        for j in range(len(nums)):
            if nums[i] + nums[j] == target:
                return i,j
print(twosum(nums,target))
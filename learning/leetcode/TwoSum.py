nums = [ 1, 2, 3, 4, 5, 6 ]
target = 10
def twosum(nums,target):
    for i in range(len(nums) - 1):
        for j in range(len(nums)):
            if nums[i] + nums[j] == target:
                return i,j
print(twosum(nums,target))

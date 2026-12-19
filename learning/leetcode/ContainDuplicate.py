nums = [1,2,3,4,4]

def detection(nums):
    i = -1
  
    for _ in range(i , len(nums)-1):
        i=i + 1
        j=i +1
        while j==len(nums)-1:
            
            if nums[i]==nums[j]:
                return True
            j = j+1
    return False

def detection2(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

print(detection2(nums))
    
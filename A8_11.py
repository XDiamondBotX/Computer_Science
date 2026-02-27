nums=input("").split()
nums=list(map(int, nums))
a=nums.index(max(nums))
b=nums.index(min(nums))
nums[a], nums[b]=nums[b], nums[a]
print(*nums)

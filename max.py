nums=[2,4,5,8,9]
l=nums[0]
for i in nums[1:]:
    if i>l:
        l=i
print(l)

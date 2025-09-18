nums=[4,6,7,9]
small=big=nums[0]
for i in nums[1:]:
    if i<small:small=i
    if i>big:big=i
print(small,big)

nums=[3,5,6,2,1]
s=nums[0]
for i in nums[1:]:
    if i<s:
        s=i
print(s)

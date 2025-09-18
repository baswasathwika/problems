nums=[2,4,5,7]
c=0
for i in range(len(nums)):
    if nums[i]%2!=0:
        temp=nums.pop(i)
        nums.insert(c,temp)
        c+=1
print(nums)

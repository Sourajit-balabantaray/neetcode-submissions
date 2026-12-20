class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=[]
        prefix=[1]
        suffix=[]
        mul=1
        muld=1
        for i in range(len(nums)-1):
            mul*=nums[i]
            prefix.append(mul)
        for j in range(len(nums)-1,0,-1):
            muld*=nums[j]
            suffix.append(muld)
        suffix.append(1)
        suffix.reverse()
        suffix.pop(0)
        suffix.append(1)
        for k in range(len(nums)):
            l.append(prefix[k]*suffix[k])
        return l
        
        
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        k=set(nums)
        nums=list(k)
        nums.sort()
        countmax=0
        count=1
        if nums==[]:
            return 0
        for i in range(len(nums)-1):
            if nums[i+1]-nums[i]!=1:
                if countmax<count:
                    countmax=count
                count=0
            count+=1
        if count>countmax:
            countmax=count
        return countmax
        
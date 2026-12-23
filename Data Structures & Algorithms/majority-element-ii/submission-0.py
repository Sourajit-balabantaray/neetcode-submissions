class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        seen={}
        l=[]
        for i in nums:
            if i in seen:
                seen[i]+=1
            else:
                seen[i]=1
        for j,k in seen.items():
            if k>(len(nums)//3):
                l.append(j)
        return l   
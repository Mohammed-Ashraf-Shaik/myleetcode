class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans=[]
        sums=0
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            target=-nums[i]
            s=i+1
            e=len(nums)-1
            while(s<e):
                sums=nums[s]+nums[e]
                if sums<target:
                    s+=1
                elif sums>target:
                    e-=1
                else:
                    ans.append([nums[i],nums[s],nums[e]])
                    s+=1
                    e-=1
                    while s<e and nums[s]==nums[s-1]:
                        s+=1
                    while s<e and nums[e]==nums[e+1]:
                        e-=1
        return ans
        
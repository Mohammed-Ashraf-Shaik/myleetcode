class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        s=0
        e=len(numbers)-1
        sums=0
        while(s<e):
            sums=numbers[s]+numbers[e]
            if sums>target:
                e-=1
            elif sums<target:
                s+=1
            else:
                return [s+1,e+1]
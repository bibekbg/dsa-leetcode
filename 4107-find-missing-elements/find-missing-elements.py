class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        num1 = sorted(nums) 
        a,b =num1[0],len(nums)-1
        new = [i for i in range(a,num1[b]+1) if i not in num1]
        if len(new)>=1:
            return new
        else:
            return []
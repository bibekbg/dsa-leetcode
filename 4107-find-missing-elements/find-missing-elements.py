class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
     uni = set(range(min(nums) , max(nums)+1))
     return(sorted(uni - set(nums)))
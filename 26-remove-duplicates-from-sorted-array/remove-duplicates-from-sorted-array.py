class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        a = 0 
        for i in range(1,len(nums)):
            if nums[a]  != nums[i]:
                a +=1
                nums[a] = nums[i]
        return a+1






                




        
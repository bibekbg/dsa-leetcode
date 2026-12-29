class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        a= 0
        me = []
        for i in range(len(nums)):
            if nums[i] != val:
                a +=1
                me.append(nums[i])
        nums[:] = me
        return a

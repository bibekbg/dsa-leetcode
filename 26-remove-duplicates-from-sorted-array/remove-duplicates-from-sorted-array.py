class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nw = sorted(nums)
        new  = []
        for i in range(len(nums)):
           if nw[i] not in new :
                new.append(nw[i])
        nums[:] = new  
        return len(new)

            
             

       



                




        
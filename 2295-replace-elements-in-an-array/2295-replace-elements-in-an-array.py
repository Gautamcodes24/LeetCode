class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hm = {}
        for indx , num in enumerate(nums):
            hm[num] = indx
        for val , rep in operations:
            indx = hm.get(val,None)
            if indx != None:
                nums[indx] = rep
                hm[rep] = indx
        return nums
        
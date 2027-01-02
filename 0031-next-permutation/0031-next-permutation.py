class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        indx = -1
        for i in range(n-2,-1,-1):
            if nums[i] < nums[i+1]:
                indx = i
                break
        if indx == -1:
            nums.reverse()
            return
        #just greater ele than indx ele
        for i in range(n-1,indx,-1):
            if nums[i] > nums[indx]:
                nums[indx] , nums[i] = nums[i] , nums[indx]
                break
        #sort the indx ele 
        nums[indx+1:] = reversed(nums[indx+1:])
        return
        
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = 0

        for indx, num in enumerate(nums):
            prefix += num
            nums[indx] = prefix

        total = nums[-1]
        min_diff = float("inf")
        best_indx = 0

        for i, nm in enumerate(nums):
            left_avg = nm // (i + 1)
            right_count = n - i - 1
            right_avg = (total - nm) // right_count if right_count > 0 else 0

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_indx = i

        return best_indx
class Solution:
    def secondHighest(self, s: str) -> int:
        nums = [num for num in s if num.isdigit()]
        first = second = -1
        for num in nums:
            n = int(num)
            if n > first:
                second = first
                first = n
            elif first > n > second:
                second = n
        return second if first != second else -1
        
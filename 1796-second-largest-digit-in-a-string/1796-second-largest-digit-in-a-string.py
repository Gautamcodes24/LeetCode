class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for num in s:
            if num.isdigit():
                n = int(num)
                if n > first:
                    second = first
                    first = n
                elif first > n > second:
                    second = n
        return second
        
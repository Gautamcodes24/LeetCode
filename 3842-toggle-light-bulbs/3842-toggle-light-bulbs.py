from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        return sorted([val for val , fr in count.items() if fr % 2 != 0])

        
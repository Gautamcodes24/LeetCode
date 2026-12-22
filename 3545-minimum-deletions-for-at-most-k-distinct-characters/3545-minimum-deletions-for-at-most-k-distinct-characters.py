from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        count = sorted(freq.items() , key=lambda x:x[1] , reverse=True)
        ans = 0
        while len(count) > k:
            ans += count.pop()[1]
        return ans
        
        
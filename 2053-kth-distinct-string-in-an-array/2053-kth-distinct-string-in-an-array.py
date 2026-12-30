
# --------------Approach 1 but memory problem-----------------------------
# from collections import Counter
# class Solution:
#     def kthDistinct(self, arr: List[str], k: int) -> str:
#         dic = Counter(arr)
#         arr = [word for word , count in dic.items() if count == 1]
#         if len(arr) >= k:
#             return arr[k-1]
#         else:
#             return ""
# --------------Approach 2 Using dict and count -------------------------
from collections import Counter
class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        dic = Counter(arr)
        count = 0
        for word in arr:
            if dic[word] == 1:
                count += 1
            if count == k:
                return word
        return ""
        
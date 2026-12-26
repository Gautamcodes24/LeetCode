class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        overlap = []
        start, end = -1, -1
        for indx, st in enumerate(intervals):
            # Overlap if neither interval ends before the other starts
            if st[0] <= newInterval[1] and newInterval[0] <= st[1]:
                if start < 0:
                    start = indx
                overlap.append(st)
                end = indx
        # No overlap: insert newInterval in sorted order
        if not overlap:
            for indx, st in enumerate(intervals):
                if newInterval[1] < st[0]:
                    return intervals[:indx] + [newInterval] + intervals[indx:]
            return intervals + [newInterval]
        # Compare start and end values explicitly (avoids list-comparison bugs)
        ans = [
            min(overlap[0][0], newInterval[0]),
            max(overlap[-1][1], newInterval[1]),
        ]
        part1 = intervals[:start]
        part2 = intervals[end + 1 :]
        return part1 + [ans] + part2
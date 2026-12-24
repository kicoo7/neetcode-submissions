class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        results = []
        has_overlap = False
        is_appended = False
        to_compare = newInterval

        for i, (start,end) in enumerate(intervals):
            # before no overlap
            if end < newInterval[0]:
                results.append([start,end])
            # after
            elif start > newInterval[1]:
                results.append(newInterval)
                return results + intervals[i:]

            else:
                newInterval = [min(newInterval[0], start), max(newInterval[1], end)]
            

        results.append(newInterval)
        return results
            

        
        
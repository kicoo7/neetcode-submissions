class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = defaultdict(list)
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            count[key].append(strs[i])

        
        return list(count.values())
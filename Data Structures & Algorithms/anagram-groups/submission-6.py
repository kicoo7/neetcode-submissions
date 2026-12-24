class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_hm = defaultdict(list)

        for st in strs:
            letter_count=[0] * 26
            for letter in st:
                index = ord(letter) - ord("a")
                letter_count[index] += 1
            
            group_hm[tuple(letter_count)].append(st)

        return [arr for k, arr in group_hm.items()]
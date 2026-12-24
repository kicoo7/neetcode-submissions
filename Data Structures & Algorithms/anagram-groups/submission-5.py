class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_hm = defaultdict(list)
       
        for st in strs:
            letter_count=[0 for i in range(0,26)]
            for letter in st:
                index = ord(letter) - ord("a")
                letter_count[index] += 1
            
            group_hm[str(letter_count)].append(st)

        return [items for i,items in group_hm.items()]
            
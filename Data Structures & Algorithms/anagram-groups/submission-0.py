class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for st in strs:
            key = "".join(sorted(list(st)))  
            
            if result.get(key) is None:
                result[key] = [st]
            else:
                result[key].append(st)

        return [res_arr for res_arr in result.values()]



        
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        hash_map = {
            2: ['a', 'b', 'c'],
            3: ['d', 'e', 'f'],
            4: ['g', 'h', 'i'],
            5: ['j', 'k', 'l'],
            6: ['m', 'n', 'o'],
            7: ['p', 'q', 'r','s'],
            8: ['t', 'u', 'v'],
            9: ['w', 'x', 'y', 'z']
        }

        results = []
        options = []

        for digit in digits:
            options.append(hash_map[int(digit)])

        if len(options) == 0:
            return results

        def dfs(start, currentCombination):
            if len(currentCombination) == len(digits):
                results.append("".join(currentCombination))
                return

            for i in range(0, len(options[start])):
                currentCombination.append(options[start][i])
                dfs(start+1, currentCombination)
                currentCombination.pop()



        dfs(0, [])
        return results
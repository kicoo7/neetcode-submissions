class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        results = dict()
        final_result = []

        for i, num in enumerate(nums):
            remaining = target-num
            print("num, rem", num, remaining)

            if results.get(num) is None:
                results[num] = [i]
            else:
                results[num].append(i)

            if results.get(remaining) is not None:
                for j in results[remaining]:
                    if i == j:
                        continue
                    else:
                        return sorted([i, j])
                         
        
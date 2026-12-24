class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'{':'}', '[':']', '(':')'}
        stack = []

        for i in range(len(s)):
            if s[i] in pairs.keys():
                stack.append(pairs[s[i]])

            elif len(stack) == 0 or stack.pop() != s[i]:
                return False


        return len(stack) == 0




        
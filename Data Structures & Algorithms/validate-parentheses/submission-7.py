class Solution:
    def isValid(self, s: str) -> bool:
       stack = []
       hash_map = {
            ")" : "(",
            "}" : "{",
            "]": "["
       }

       for c in s:
            if hash_map.get(c):

                if len(stack) == 0 or stack.pop() != hash_map.get(c):
                    return False

            else:
                stack.append(c)
               
       if len(stack) == 0:
            return True
        
       return False
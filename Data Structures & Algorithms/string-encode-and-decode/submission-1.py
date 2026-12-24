class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for st in strs:
            result+=str(len(st))+'#'+st

        print("encode", result)
        return result


    def decode(self, s: str) -> List[str]:
        result = []

        length = 0
        i = 0
        while i < len(s):
            j = i
            print("i", i, j)

            while s[j] != '#':
                j+=1
            
            print(i,j,s[i:j])
            length = int(s[i:j])
            
            if length == 0:
                result.append("")
            else:
                result.append(s[j+1:length+j+1])
            
            i = j + 1 + length
            print("i",i)

        return result

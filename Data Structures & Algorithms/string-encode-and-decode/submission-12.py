class Solution:

    def encode(self, strs: List[str]) -> str:
        s =""
        for ch in strs:
            length = str(len(ch))
            s += length + "#" + ch
        return s
    def decode(self, s: str) -> List[str]:
        strs = []
        n = len(s)
        i = 0 
        j = 0 
        while i < n:
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            ch = s[i: i+length]
            strs.append(ch)
            i = i+length
            j = i
            
        return strs

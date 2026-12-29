class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        longest = 0
        hashmap = {}
        changes = 0 
        maxFreq = 0
        for j in range(len(s)):
            hashmap[s[j]] = hashmap.get(s[j] ,0 ) + 1   
            maxFreq = max(maxFreq , hashmap[s[j]])
            changes = (j - l + 1) - maxFreq
            while changes > k:
                hashmap[s[l]] = hashmap.get(s[l],0) - 1 
                l += 1
                changes = (j - l + 1)  - maxFreq
            longest = max(longest , (j - l + 1))
        return longest
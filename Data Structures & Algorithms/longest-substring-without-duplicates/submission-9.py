class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashmap={}
        l = 0 
        maximum = 0 
        for j in range(len(s)): 
            if s[j] in hashmap:
                l = max(hashmap[s[j]] + 1 , l)
            hashmap[s[j]] = j
            maximum = max(maximum , j-l+1)
        return maximum
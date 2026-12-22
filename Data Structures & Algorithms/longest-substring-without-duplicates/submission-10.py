class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0 
        left = 0 
        hashmap =  {}
        for right in range(len(s)):
            while s[right] in hashmap:
                hashmap[s[left]]=hashmap.get(s[left] , 0) - 1 
                if hashmap[s[left]] <= 0:
                    hashmap.pop(s[left])
                left += 1
            hashmap[s[right]] = hashmap.get(s[right],0) + 1 
            res = max(res, right - left + 1)
        return res
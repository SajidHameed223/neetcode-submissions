class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:    
        result = []
        hashmap = defaultdict(list)
        for s in strs:
            arr = [0] * 26
            for ch in s:
                arr[ord(ch)-ord('a')] += 1
            arr = tuple(arr)
            hashmap[arr].append(s) 
        return [st for st in hashmap.values()]
    
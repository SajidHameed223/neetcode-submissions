class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        result = []
        for key , value in hashmap.items():
            buckets[value].append(key)
        for i in range(len(buckets) - 1, -1 ,-1):
            if buckets[i]:
                for j in range(len(buckets[i])):
                    if len(result) == k:
                        return result
                    else:
                        result.append(buckets[i][j])
        return result
        
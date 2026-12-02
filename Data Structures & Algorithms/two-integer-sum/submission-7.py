class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            reminder = target - nums[i]
            if reminder not in hashmap:
                hashmap[nums[i]] = i
            else:
                return [hashmap[reminder], i]

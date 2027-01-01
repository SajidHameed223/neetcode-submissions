class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Brute Case Solution Linear Search and Optimal Solution is Binary search
        minimum = float("inf")
        for num in nums:
            minimum = min(num , minimum)
        return minimum 
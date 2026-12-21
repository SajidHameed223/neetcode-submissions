class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums = sorted(nums)
        for i in range(len(nums) - 2):
            if i != 0 and nums[i- 1] == nums[i]: continue
            left , right = i + 1 , len(nums) - 1
            while left < right:
                # print("left",nums[left])
                # print("right",nums[right])
                if nums[i] + nums[left] + nums[right] == 0:
                    result.append([nums[i] , nums[left] , nums[right]])
                    left += 1 
                    right -= 1
                    while left < right and nums[left-1] == nums[left]:
                        left += 1
                    while left < right and nums[right+1] == nums[right]:
                        right -= 1
                elif nums[i] + nums[left] + nums[right] < 0 :
                    left +=1
                else:
                    right -= 1
            
        return result 
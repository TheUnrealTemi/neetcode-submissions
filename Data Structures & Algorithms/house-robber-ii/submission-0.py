class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def helper(houses):
            for i in range(1, len(houses)):
                if i == 1:
                    houses[i] = max(houses[i], houses[i-1])
                else:
                    houses[i] = max(houses[i]+houses[i-2], houses[i-1])
            return houses[-1]
        
        if len(nums) == 1:
            return nums[0]
        return max(helper(nums[:-1]), helper(nums[1:]))
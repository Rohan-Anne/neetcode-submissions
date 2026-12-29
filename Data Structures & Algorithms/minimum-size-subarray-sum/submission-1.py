class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # 2 1 5 1 5 3
        #     s   e
        # currentSum = 11

        start = 0
        end = 0
        minSize = None
        currentSum = 0
        while end < len(nums):
            currentSum += nums[end]
            while currentSum - nums[start] >= target:
                currentSum -= nums[start]
                start += 1
            if currentSum >= target:
                if minSize is None or (end - start + 1) < minSize:
                    minSize = end - start + 1
            end += 1

        if not minSize:
            return 0
        return minSize

            
        
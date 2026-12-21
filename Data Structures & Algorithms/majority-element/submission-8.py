class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        candidate = nums[0]
        count = 1
        for i in range(1, len(nums)):
            if count == 0:
                candidate = nums[i]
                count = 1
                continue
            if nums[i] == candidate:
                count += 1
            else:
                count -= 1
            print(candidate)
            print(count)
        return candidate
        
        
        

        
        
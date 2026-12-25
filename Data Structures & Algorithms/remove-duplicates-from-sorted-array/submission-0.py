class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        currentValue = nums[0]
        k = 1
        for i in range(1, len(nums)):
            if nums[i] != currentValue:
                currentValue = nums[i]
                nums[k] = currentValue
                k += 1
        return k                      
        


        
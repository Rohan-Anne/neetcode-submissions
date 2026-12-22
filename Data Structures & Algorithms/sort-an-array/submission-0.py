class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        for i in range(1, len(nums)):
            currentIndex = i
            while currentIndex > 0:
                if nums[currentIndex - 1] > nums[currentIndex]:
                    temp = nums[currentIndex - 1]
                    nums[currentIndex - 1] = nums[currentIndex]
                    nums[currentIndex] = temp
                else:
                    break
                currentIndex -= 1
        return nums
            
                
        
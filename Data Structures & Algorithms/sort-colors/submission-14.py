class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # need scan index where everything between leftBoundary and scanIndex are 1's
        # lb
        #     si   
        # 0 1 2 1
        leftBoundary = 0
        rightBoundary = len(nums) - 1
        scanIndex = 0
        while scanIndex <= rightBoundary:
            if nums[scanIndex] == 1:
                scanIndex += 1
            elif nums[scanIndex] == 0:
                temp = nums[scanIndex]
                nums[scanIndex] = nums[leftBoundary]
                nums[leftBoundary] = temp
                leftBoundary += 1
                scanIndex += 1
            elif nums[scanIndex] == 2:
                temp = nums[scanIndex]
                nums[scanIndex] = nums[rightBoundary]
                nums[rightBoundary] = temp
                rightBoundary -= 1

                





        




        
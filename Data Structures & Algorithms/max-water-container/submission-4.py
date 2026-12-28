class Solution:

    def area(self, heights, leftIndex, rightIndex):
        return (rightIndex - leftIndex) * min(heights[rightIndex], heights[leftIndex])
    
    def maxArea(self, heights: List[int]) -> int:
        start = 0
        end = len(heights) - 1
        maxArea = 0
        while start < end:
            currentArea = self.area(heights, start, end)
            if currentArea > maxArea:
                maxArea = currentArea
            if heights[start] <= heights[end]:
                start += 1
            else:
                end -= 1
        return maxArea

        
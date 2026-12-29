class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # 2 4 5 8
        start = 0
        end = k - 1
        index = k
        distanceToBeat = abs(arr[start] - x)
        while index < len(arr):
            currentDistance = abs(arr[index] - x)
            if currentDistance < distanceToBeat:
                end = index
                start = end + 1 - k
                distanceToBeat = abs(arr[start] - x)
            index += 1
        return arr[start:end + 1]

        
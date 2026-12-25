import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = dict()
        for i in range(len(nums)):
            if nums[i] in frequencies:
                frequencies[nums[i]] += 1
            else:
                frequencies[nums[i]] = 1
        frequenciesHeap = []
        for key in frequencies:
            frequenciesHeap.append((-1 * frequencies[key], key))
        heapq.heapify(frequenciesHeap)
        elements = []
        for i in range(k):
            currentTuple = heapq.heappop(frequenciesHeap)
            elements.append(currentTuple[1])
        return elements

        
        
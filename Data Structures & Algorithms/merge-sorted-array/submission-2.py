class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        writeIndex = len(nums1) - 1
        first = m - 1
        second = n - 1
        while first >= 0 and second >= 0:
            if nums1[first] >= nums2[second]:
                nums1[writeIndex] = nums1[first]
                first -= 1
            else:
                nums1[writeIndex] = nums2[second]
                second -= 1
            writeIndex -= 1
        
        while second >= 0:
            nums1[writeIndex] = nums2[second]
            second -= 1
            writeIndex -= 1
        
    




            # 10 20 20 40 0 0

            # 1 2
    
        

        
                
        
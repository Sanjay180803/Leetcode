class Solution:
    def binary_search(self, l: int, r: int, nums: List[int], target: int) -> bool:
        if l>r:
            return False
        m=(l+r)//2
        if nums[m]==target:
            return True
        elif nums[m]>target:
            return self.binary_search(l,m-1,nums,target)
        else:
            return self.binary_search(m+1,r,nums,target)
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in matrix:
            if target>i[-1]:
                continue
            else:
                return self.binary_search(0, len(i) - 1, i, target)
        return False
        
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j=0,len(heights)-1
        area=0
        while i<j:
            ar=min(heights[i],heights[j])*(j-i)
            print(ar)
            area=max(ar,area)
            if heights[i]<heights[j]:
                i=i+1
            else:
                j=j-1
        return area

        
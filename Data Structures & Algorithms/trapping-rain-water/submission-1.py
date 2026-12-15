class Solution:
    def trap(self, height: List[int]) -> int:
        n= len(height)
        leftarr=[0]*n
        rightarr=[0]*n
        if n==0:
            return 0
        leftarr[0]=height[0]
        for i in range(1,n):
            leftarr[i]=max(leftarr[i-1],height[i])

        rightarr[n-1]=height[n-1]
        for j in range(n-2,-1,-1):
            rightarr[j]=max(rightarr[j+1],height[j])

        water=0
        for i in range(0,n-1):
            water=water+min(leftarr[i],rightarr[i])-height[i]
        
        return water




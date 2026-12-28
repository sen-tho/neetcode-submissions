class Solution:
    def trap(self, height: List[int]) -> int:
        # Two pointers, l = 0, r = len(height) - 1
        # While loop condition l < r
        # store maxL height and maxR height in two variables
            # initialized to 0 
        # check if current l pointer value is less than maxL:
            
        l,r = 0, len(height) - 1
        maxL = maxR = res = 0
        while l < r:
            maxL = max(height[l], maxL)
            maxR = max(height[r], maxR)
            
            if height[l] < min(maxL,maxR):
                res += maxL - height[l]
            if height[r] < min(maxL, maxR):
                res += maxR - height[r]
            
            if height[l] < height[r]:
                l +=1
            else:
                r -= 1

        # maxL,maxR = height[l], height[r]
        # while l < r:
        #     if height[l] < height[r]:
        #         res += min(maxL,maxR) - height[l]
        #         l += 1
        #         maxL = max(maxL, height[l])
        #     else:
        #         res += min(maxL,maxR) - height[r]
        #         r -= 1
        #         maxR = max(maxR, height[r])
        return res    
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Since calculating triplets of an array that meet target sum:
            # Sort the list in ascending order to be able to calculate the sum with 2 pointers 
            # Want to use a for loop incremeneting over list as i with 2 pointers (l as 1 ahead of i and r at end of list). With an ordered list this is achievable as the largest values will be at the right end of the list with the lowest at the left, allowing us to 'squeeze' the 2 pointers until they reach a target sum
        # data structures: res : [[indice1,i2,i3], [i1,i2,i3]]
        # for loop as i iterating over range of nums
        
        #Sort nums
        nums.sort()
        #initialize pointers
        r = len(nums) - 1
        res = []

        for i in range(len(nums)-2):
            if nums[i] > 0:
                return res
            
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                target = nums[i] + nums[l] + nums[r]
                if target < 0:
                    l += 1
                elif target > 0:
                    r -= 1
                else:
                    res.append([nums[i],nums[l],nums[r]])
                    r -= 1
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
        return res
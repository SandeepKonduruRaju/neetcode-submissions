class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
       
        res = []
        nums = sorted(nums)
        for i in range(len(nums)):
            j = i + 1
            k = len(nums)-1
            if nums[i] == nums[i-1] and i>0:
                continue
            while j < k:
                sum = nums[i] + nums[j] + nums[k]
                if sum == 0:
                    res.append([nums[i],nums[j],nums[k]])
                    while j < k and nums[j] == nums[j+1]:
                        j += 1
                    while j < k and nums[k] == nums[k-1]:
                        k -= 1
                    j += 1
                    k -= 1
                elif sum < 0:
                    j += 1
                elif sum > 0:
                    k-= 1
        return res

                

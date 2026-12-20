class Solution(object):
    def subArrayRanges(self, nums):
        ans = 0
        n = len(nums)

        for i in range(n):
            mn = nums[i]
            mx = nums[i]

            for j in range(i, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])

                ans += mx - mn

        return ans
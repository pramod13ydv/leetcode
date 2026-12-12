class Solution:
    def buildArray(self, nums):
        ans = []

        for i in range(len(nums)):
            ans.append(nums[nums[i]])

        return ans


nums = [0, 2, 1, 5, 3, 4]

obj = Solution()
result = obj.buildArray(nums)

print("Input:", nums)
print("Output:", result)
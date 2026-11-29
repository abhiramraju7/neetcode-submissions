class Solution:
    def rob(self, nums: List[int]) -> int:

        # nums.append(0)
        # nums.append(0)

        # for i in range(len(n-3), -1, -1):
        #     nums[i] = max(nums[i+2])

        rob1, rob2 = 0, 0

        for n in nums:
            temp = max(n+rob1, rob2)
            rob1 = rob2
            rob2 = temp
        
        return rob2

        
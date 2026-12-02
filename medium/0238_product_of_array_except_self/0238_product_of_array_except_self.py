class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        return self.o1_space(nums)


    def on_space(self, nums: list[int]) -> list[int]:
        prefix, postfix = [1 for _ in range(len(nums))], [1 for _ in range(len(nums))]
        prefix_product, postfix_product = 1, 1
        for i in range(0, len(nums)):
            prefix[i] = prefix_product
            prefix_product*= nums[i]
        for i in range(len(nums) - 1, -1, -1):
            postfix[i] = postfix_product
            postfix_product *= nums[i]
        return [i*j for i, j in zip(prefix, postfix)]


    def o1_space(self, nums: list[int]) -> list[int]:
        ans = [1 for _ in range(len(nums))]
        prefix_product = 1
        for i in range(0, len(nums)):
            ans[i] = prefix_product
            prefix_product*= nums[i]
        postfix_product = 1
        for i in range(len(nums) - 1, -1, -1):
            ans[i] *= postfix_product
            postfix_product*=nums[i]
        return ans

    def using_div(self, nums: list[int]) -> list[int]:
        zero_counts = sum(1 if n == 0 else 0 for n in nums)
        all_product = 1
        for n in nums:
            all_product*=n if n != 0 else 1

        if zero_counts == 0:
            ans = [all_product // n for n in nums]
            return ans
        elif zero_counts == 1:
            ans = [all_product if n == 0 else 0 for n in nums]
            return ans
        else:
            return [0 for _ in range(len(nums))]


from functools import reduce

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        if nums[0] == 0:
            prefix_product = [1]
            zero_count += 1
        else:
            prefix_product = [nums[0]]
        for i in range(1, len(nums)):
            if nums[i] == 0:
                zero_count += 1
                prefix_product.append(prefix_product[i - 1])
            else:
                prefix_product.append(nums[i] * prefix_product[i - 1])
        if zero_count >= 2:
            return [0] * len(nums)
        elif zero_count == 1:
            output = []
            for i in range(len(nums)):
                if nums[i] == 0:
                    output.append(prefix_product[-1])
                else:
                    output.append(0)
            return output
        else:
            output = []
            for i in range(len(nums)):
                output.append(prefix_product[-1] // nums[i])
            return output
        
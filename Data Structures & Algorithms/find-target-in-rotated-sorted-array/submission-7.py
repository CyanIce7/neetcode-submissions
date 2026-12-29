class Solution:
    def search(self, nums: List[int], target: int) -> int:
        b = 0
        e = len(nums) - 1
        while b < e:
            m = (b + e) // 2
            if nums[m] > nums[e]:
                b = m + 1
            else:
                e = m
        
        pivot = b
        b = 0
        e = len(nums) - 1

        if target >= nums[pivot] and target <= nums[e]:
            b = pivot
        else:
            e = pivot - 1
        
        while b <= e:
            m = (b + e) // 2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                e = m - 1
            elif nums[m] < target:
                b = m + 1
        
        return -1
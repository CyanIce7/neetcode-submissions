class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        b, c = 0, 0  # Initialize pointers
        nums.sort()
        output = []
        if nums[0] > 0 or nums[-1] < 0:
            return []
        elif nums[0] == 0 and nums[-1] == 0 and len(nums) >= 3:
            return [[0, 0, 0]]
        for a in range(len(nums) - 2):
            if a > 0 and nums[a] == nums[a - 1]:
                continue

            b = a + 1
            c = len(nums) - 1
            while b < c:
                if nums[a] + nums[b] + nums[c] == 0:
                    output.append([nums[a], nums[b], nums[c]])
                    b += 1
                    c -= 1
                    while b < c and nums[b] == nums[b - 1]:
                        b += 1
                    while b < c and nums[c] == nums[c + 1]:
                        c -= 1
                elif nums[a] + nums[b] + nums[c] > 0:  # Number too large
                    c -= 1
                else:  # Number too small
                    b += 1
            a += 1
        return output



# List: [-4,-1,-1,0,1,2]
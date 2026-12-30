class Solution:
    def trap(self, height: List[int]) -> int:
        total_water = 0

        # Forwards pass
        l = 0
        r = 0
        temp = 0

        while r < len(height):
            if l == r:
                r += 1
            elif height[l] > height[r]:
                temp += (height[l] - height[r])
                r += 1
            elif height[l] <= height[r]:
                total_water += temp
                l = r
                temp = 0

        left_limit = l

        # Backwards pass
        l = len(height) - 1
        r = len(height) - 1
        temp = 0

        while l > left_limit:
            if l == r:
                l -= 1
            elif height[l] < height[r]:
                temp += (height[r] - height[l])
                l -= 1
            elif height[l] >= height[r]:
                total_water += temp
                r = l
                temp = 0
        total_water += temp

        return total_water

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        b = 0
        e = len(heights) - 1
        max_area = 0
        while b < e:
            left_bar_h = heights[b]
            right_bar_h = heights[e]
            area = min(left_bar_h, right_bar_h) * (e - b)
            max_area = max(max_area, area)

            if left_bar_h < right_bar_h:
                b += 1
            elif right_bar_h < left_bar_h:
                e -= 1
            else:
                b += 1
                e -= 1

        return max_area
        
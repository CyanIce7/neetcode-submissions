class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # All rectangles must touch the bottom row
        # Use a stack to build rectangles
        max_so_far = 0
        stack = []  # Tuple: Index [0], Height [1]

        stack.append([0, heights[0]])
        for i in range(1, len(heights)):
            curr_elem = (i, heights[i])
            start_index = i
            while len(stack) >= 1 and stack[-1][1] > curr_elem[1]:
                popped_bar = stack.pop()
                max_so_far = max(max_so_far, popped_bar[1] * (curr_elem[0] - popped_bar[0]))
                start_index = popped_bar[0]
            stack.append((start_index, curr_elem[1]))
            # print(stack, max_so_far)

        final_index = len(heights) - 1
        for elem in stack:
            max_so_far = max(max_so_far, elem[1] * (final_index - elem[0] + 1))
        
        return max_so_far

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        mono_stack = []  # Decreasing stack
        output = [0 for i in temperatures]
        for i, t in enumerate(temperatures):
            while len(mono_stack) > 0 and mono_stack[-1][1] < t:
                removed_elem = mono_stack.pop()
                output[removed_elem[0]] = i - removed_elem[0]
            mono_stack.append((i, t))
        return output



        
class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            stack.append(ast)
            while len(stack) > 1:
                behind = stack[-2]
                ahead = stack[-1]
                if behind > 0 and ahead < 0:
                    if abs(behind) == abs(ahead):
                        stack.pop()
                        stack.pop()
                    elif abs(behind) > abs(ahead):
                        stack.pop()
                    elif abs(behind) < abs(ahead):
                        temp = stack.pop()
                        stack.pop()
                        stack.append(temp)
                else:
                    break
        return stack


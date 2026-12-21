class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        by_pos = []
        stack = []
        for i in range(len(position)):
            by_pos.append((position[i], speed[i]))
        by_pos.sort(key=lambda x: x[0])

        for i in range(len(by_pos)):
            stack.append(by_pos[i])

            # Checking if two cars merge into a fleet
            while len(stack) >= 2 and stack[-1][1] < stack[-2][1]:
                car_ahead = stack.pop()
                car_behind = stack.pop()

                car_ahead_eta = (target - car_ahead[0])/car_ahead[1]
                car_behind_eta = (target - car_behind[0])/car_behind[1]

                if car_behind_eta <= car_ahead_eta:
                    stack.append(car_ahead)
                else:
                    stack.append(car_behind)
                    stack.append(car_ahead)
                    break
        return len(stack)
        
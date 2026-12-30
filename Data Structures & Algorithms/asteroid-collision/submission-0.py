class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for i in range(len(asteroids)):
            asteroidBroken = False
            if asteroids[i] < 0:
                while stack:
                    if stack[-1] > 0:
                        if abs(stack[-1]) < abs(asteroids[i]):
                            stack.pop()
                        elif abs(stack[-1]) == abs(asteroids[i]):
                            stack.pop()
                            asteroidBroken = True
                            break
                        else:
                            asteroidBroken = True
                            break
                    else:
                        break
                if not asteroidBroken:
                    stack.append(asteroids[i])

            else:
                stack.append(asteroids[i])
        return stack

                            




            
        
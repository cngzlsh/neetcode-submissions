class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            
            app = True

            while stack and stack[-1] > 0 and a < 0:
                last = stack[-1]
                app = False
                if abs(a) > abs(last):
                    stack.pop()
                    app = True
                elif abs(a) == abs(last):
                    stack.pop()
                    app = False
                    break
                else:
                    app = False
                    # new asteroid smaller, last asteroid remains
                    break
            
            if app:
                stack.append(a)
        
        return stack


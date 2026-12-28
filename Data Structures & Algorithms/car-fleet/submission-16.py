class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [(p,s) for p,s in zip(position,speed)]
        pair.sort(reverse=True)

        # for i in range(len(stack)-1, -1, -1):
        #     pos, spd = stack[i][0], stack[i][1]
        #     time = ((target - pos) / spd)
        #     if not fleet or time > fleet[-1]:
        #         fleet.append(time)
        # return len(fleet)

        stack = []
        for p, s in pair:
            duration = (target - p) / s
            if not stack or duration > stack[-1]:
                stack.append(duration)
        return len(stack)
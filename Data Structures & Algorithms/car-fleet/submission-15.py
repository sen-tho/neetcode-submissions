class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        fleet = []

        for pos,spd in zip(position,speed):
            stack.append((pos,spd))
        stack.sort()

        for i in range(len(stack)-1, -1, -1):
            pos, spd = stack[i][0], stack[i][1]
            time = ((target - pos) / spd)
            if not fleet or time > fleet[-1]:
                fleet.append(time)
        return len(fleet)
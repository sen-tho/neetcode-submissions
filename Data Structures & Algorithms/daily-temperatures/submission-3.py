class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temps = [] # : [index, value]
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while temps and temp > temps[-1][1]:
                tempIndex, tempVal = temps.pop()
                res[tempIndex] = i - tempIndex
            temps.append([i, temp])
        return res
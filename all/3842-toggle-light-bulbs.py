'''
2026/12/26 daily challenge

simulation approach
'''


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lights = [0] * 101
        for v in bulbs:
            lights[v] ^= 1
        return [i for i, v in enumerate(lights) if v]


'''
2026/12/27 daily challenge

don't overthink it, just answer what the problem asks for.
'''


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"


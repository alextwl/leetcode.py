'''
2026/11/28 daily challenge

harmonic series + greedy method approach

learnt from official editorial:
https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/editorial/#approach-harmonic-series--greedy
'''


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])
        max_factor = max(v for v, _ in items)
        min_price2 = items[0][1] * 2

        # build frequency for all factors
        freq = [0] * (max_factor + 1)
        for v, _ in items:
            freq[v] += 1
        for i in range(1, max_factor + 1):
            if freq[i]:
                for j in range(i * 2, max_factor + 1, i):
                    freq[i] += freq[j]

        ans = 0
        for v, p in items:
            if p > min_price2:
                break
            cnt = freq[v] - 1
            take = min(cnt, budget // p)
            ans += take * 2  # buy 1 get 1 free
            budget -= take * p
        # spend remaining money without free copies
        ans += budget // (min_price2 >> 1)
        return ans


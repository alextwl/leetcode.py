'''
2026/12/29 daily challenge

dynamic programming + bitmask + topological sort approach

learnt from official editorial:
https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/editorial/#approach-bitmask-dynamic-programming
'''


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        g = [0] * n  # g[i] = bitmask of other nodes having edges to node i
        for u, v in edges:
            g[v] |= 1 << u  # u -> v, set u-bit in v

        node_prop = [(1 << i, incoming_mask, weight) for i, (incoming_mask, weight) in enumerate(zip(g, score))]
        # dp[visited_nodes_bitmask] = maximum profit
        dp = [-1] * (1 << n)
        dp[0] = 0

        # brute force all combinations in topological order
        for visited_mask in range(1 << n):
            if dp[visited_mask] == -1:
                # unreachable
                continue
            visited_profit = dp[visited_mask]
            visited_node_count = visited_mask.bit_count() + 1
            for node_mask, incoming_mask, weight in node_prop:
                if visited_mask & node_mask or \
                        visited_mask & incoming_mask != incoming_mask:
                    # already visited or cannot make transition to incoming_mask state
                    continue
                # visiting current node and 
                mask = visited_mask | node_mask
                dp[mask] = max(dp[mask], visited_profit + visited_node_count * weight)

        return dp[-1]


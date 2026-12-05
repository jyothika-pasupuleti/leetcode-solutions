class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        mincost = [0] * (n+1)

        i = 2
        while i <= n:
            mincost[i] = min(cost[i-1] + mincost[i-1], cost[i-2] + mincost[i-2])
            i += 1

        return mincost[n]

        
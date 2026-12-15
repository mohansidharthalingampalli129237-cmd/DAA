class Solution:
    def stoneGameII(self, piles):
        n = len(piles)

        # Suffix sum
        suffix = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        # Memoization
        memo = {}

        def dfs(i, M):

            # All piles have been taken
            if i == n:
                return 0

            # Already calculated
            if (i, M) in memo:
                return memo[(i, M)]

            best = 0

            # Try taking X piles
            for X in range(1, min(2 * M, n - i) + 1):

                new_M = max(M, X)

                # Total remaining stones - opponent's best
                current = suffix[i] - dfs(i + X, new_M)

                best = max(best, current)

            memo[(i, M)] = best

            return best

        return dfs(0, 1)
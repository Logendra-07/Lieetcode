class Solution:
    def maxProduct(self, nums: List[int], k: int, limit: int) -> int:
        if abs(k) > sum(nums):
            return -1

        dp = {}

        for x in nums:
            ndp = {k_state: v.copy() for k_state, v in dp.items()}

            if x <= limit:
                ndp.setdefault((1, x), set()).add(x)
            else:
                ndp.setdefault((1, x), set()).add(limit + 1)

            for (parity, alt), prods in dp.items():
                nparity = 1 - parity
                nalt = alt + (x if parity == 0 else -x)
                target = ndp.setdefault((nparity, nalt), set())
                for p in prods:
                    np = p * x
                    target.add(np if np <= limit else limit + 1)

            dp = ndp

        ans = -1
        for parity in (0, 1):
            for p in dp.get((parity, k), ()):
                if p <= limit and p > ans:
                    ans = p
        return ans
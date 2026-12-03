class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        count = 0
        coins.sort(reverse=True)
        memo = {}

        def check(pendingAmount: int):
            result = []
            if pendingAmount == 0:
                return 0

            if pendingAmount in memo:
               return memo[pendingAmount]

            for coin in coins:
                if pendingAmount-coin < 0:
                    continue;

                res = check(pendingAmount-coin)
                if res != -1:
                    result.append(res+1)

            memo[pendingAmount] = min(result) if result else -1
            return memo[pendingAmount]
            
        return check(amount) if amount > 0 else 0

        
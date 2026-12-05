class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def time_to_eat(p: List[int], k: int) -> int:
            time = 0
            for pi in p:
                time += math.ceil(pi/k)
            return time

        # begin binary search
        L = 1
        # k*h >= max(piles)
        # so k >= max(piles)/h
        R = max(piles)
        bestK = max(piles)

        while L <= R:
            M = (L + R) // 2
            eating_time = time_to_eat(piles, M)
            if eating_time > h: # too slow, need to increase L
                L = M + 1
            elif eating_time <= h: # too fast, need to decrease R
                R = M - 1
                bestK = min(bestK, M)
        return bestK


        # Idea: we can naively choose max(piles) to be k. Then we can eat all
        # bananas in len(piles) hours. We know h >= len(piles)
        # The brute force solution would be to then test every value of k from
        # max(piles), max(piles)-1, max(piles)-2,...1 but this would take O(n*m) time, where
        # n = len(piles) and m = max(piles)

        # We'd need to use binary search to reduce this to O(logn) time.
        # I guess we can try to calculate the time it takes koko to eat through
        # all the bananas as a general function of k, piles[i] and len(piles),
        # then binary search our way through
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # brute force; len(piles) <= h; lower bound is 1, upper bound is max of piles 
        # Time complexity = O(mn), where m is the maximum number in pile and n is the length of array piles
        # Brute force solution will exceed time limit 
        k = 1
        j = True 
        while j:
            totalTime = 0 
            for element in piles:
                #ceiling division: math.ceil(), the opposite of floor division //
                totalTime += math.ceil(element / k)
            if totalTime <= h:
                return k
            else:
                k += 1

        
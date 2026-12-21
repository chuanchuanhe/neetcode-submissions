class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # quick select, based on quick sort
        return self.helper(points, k, 0, len(points) - 1)

    def helper(self, points: List[List[int]], k: int, s: int, e: int) -> List[List[int]]:
        if len(points) == k:
            return points
        pivot = points[e]
        pointer = s 
        for i in range(s, e):
            if self.distance(points[i]) <= self.distance(pivot):
                tmp = points[pointer]
                points[pointer] = points[i]
                points[i] = tmp
                pointer += 1 
        points[e] = points[pointer]
        points[pointer] = pivot 
        if pointer == k - 1:
            return points[0 : k]
        elif pointer < k - 1:
            return self.helper(points, k, pointer + 1, e)
        else: 
            return self.helper(points, k, s, pointer - 1)

    def distance(self, point: List[int]) -> int:
        return point[0] ** 2 + point[1] ** 2 

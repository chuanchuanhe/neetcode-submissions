class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # sorting, intuition 
        # points.sort(key=lambda p: p[0]**2 + p[1]**2)
        points.sort(key=self.distance)
        return points[0 : k]
        
    def distance(self, point: List[int]) -> int:
            return point[0] ** 2 + point[1] ** 2 
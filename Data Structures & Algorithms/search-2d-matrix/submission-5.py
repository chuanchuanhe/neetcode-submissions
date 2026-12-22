class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # binary search 
        top = 0
        bottom = len(matrix) - 1 
        L = 0
        R = len(matrix[0]) - 1
        
        mid = 0 
        while top <= bottom:
            mid = (top + bottom) //2
            if matrix[mid][0] > target:
                bottom = mid - 1
            if matrix[mid][R] < target:
                top = mid + 1    
            if target >= matrix[mid][0] and target <= matrix[mid][R]:
                break 
        # No row contains the target
        if top > bottom:
            return False

        # Binary search within the selected row
        while L <= R:
            m = (L + R) // 2
            if matrix[mid][m] == target:
                return True
            if matrix[mid][m] < target:
                L = m + 1 
            if matrix[mid][m] > target:
                R = m - 1
        
        return False 
        
            

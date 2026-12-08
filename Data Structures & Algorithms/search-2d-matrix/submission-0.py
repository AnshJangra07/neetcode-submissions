class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        row = len(matrix)
        col = len(matrix[0])
        
        low = 0
        high = (row*col)-1

        while(low<=high):
            mid = (low + high) // 2
            r = mid // col
            c = mid % col
            if target == matrix[r][c]:
                return True
            elif target < matrix[r][c]:
                high = mid-1
            else:
                low = mid+1
        return False

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for i in range(len(matrix)):
            right=len(matrix[i])-1
            left=0
            while left<=right:
                mid=(left+right)//2

                if matrix[i][mid]==target:
                    return True
                elif target> matrix[i][mid]:
                    left=mid+1
                else:
                    right=mid-1
        
        return False
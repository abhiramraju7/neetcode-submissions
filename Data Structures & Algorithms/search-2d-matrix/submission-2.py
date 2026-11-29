class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low_row = 0
        high_row = len(matrix) - 1

        while low_row <= high_row:

            row_no = (low_row+high_row)//2

            if matrix[row_no][0] <= target <=matrix[row_no][-1]:
                low_col = 0
                high_col = len(matrix[0]) - 1

                while low_col <= high_col:

                    mid_col = (low_col + high_col) // 2

                    if matrix[row_no][mid_col] == target:
                        return True
                    
                    elif matrix[row_no][mid_col] > target:
                        high_col = mid_col - 1
                    
                    else:
                        low_col = mid_col + 1
                
                return False
            
            elif target<matrix[row_no][0]:
                high_row = row_no - 1
            
            else:
                low_row = row_no + 1
        
        return False
                    
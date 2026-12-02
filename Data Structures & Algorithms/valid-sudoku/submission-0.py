class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #  행, 열, sub-box에 1~9의 자연수가 중복 없이
        okay = True

        #  행 검사
        for i in range(9):
            nums = [n for n in board[i] if n.isdigit()]
            if len(nums) != len(set(nums)):
                return False
        
        # 열 검사
        board_t = list(zip(*board))
        for i in range(9):
            nums = [n for n in board_t[i] if n.isdigit()]
            if len(nums) != len(set(nums)):
                return False
        
        # sub-box 검사
        for i in range(3):
            for j in range(3):
                nums = [board[k][l] for k in range(3*(i-1), 3*i) for l in range(3*(j-1), 3*j) if board[k][l].isdigit()]
                if len(nums) != len(set(nums)):
                    return False

        return True
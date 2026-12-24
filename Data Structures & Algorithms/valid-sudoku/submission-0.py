class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        state_rows = defaultdict(set) # 0 - 9
        state_columns = defaultdict(set)
        state_box = defaultdict(set)

        print("state", state_rows, state_columns, state_box)
        
        i = 0
        while i < 9:
            j = 0

            while j < 9:
                value = board[i][j]
                box_index = (i//3) * 3 + (j//3)

                print("value", i ,j ,value, box_index)
                if value != ".":
                    if value in state_rows[i] or value in state_columns[j] or value in state_box[box_index]:
                        return False
                    
                    state_rows[i].add(value)
                    state_columns[j].add(value)
                    state_box[box_index].add(value)

                j += 1

            i+=1

        return True



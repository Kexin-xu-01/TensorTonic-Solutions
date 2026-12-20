import numpy as np

# https://www.geeksforgeeks.org/dsa/flood-fill-algorithm/

def dfs(board, row, col, target_color, group):
    if (row < 0 or row >= len(board) or col < 0 or col >= len(board[0]) or [row,col] in group or board[row][col] != target_color):
        return

    if board[row][col] == target_color:
        group.append([row, col])

        dfs(board, row + 1, col, target_color, group)
        dfs(board, row, col + 1, target_color, group)
        dfs(board, row - 1, col, target_color, group)
        dfs(board, row, col - 1, target_color, group)

        
def go_group_liberties(board: list, row: int, col: int) -> tuple:
    """
    Returns: a tuple of two sorted coordinate lists: group and liberties.
    """

    group = []
    liberty = []
    target_color = board[row][col]

    dfs(board, row, col, target_color, group)

    for r, c in group:
        if [r+1, c] not in liberty and r+1 < len(board):
            if board[r+1][c] == 0: 
                liberty.append([r+1, c])

        if [r, c+1] not in liberty and c+1 < len(board[0]):
            if board[r][c+1] == 0:
                liberty.append([r, c+1])
            
        if [r-1, c] not in liberty and r-1 >= 0:
            if board[r-1][c] == 0:
                liberty.append([r-1, c])

        if [r, c-1] not in liberty and c-1 >= 0:
            if board[r][c-1] == 0:
                liberty.append([r, c-1])


    group = sorted(group)
    liberty = sorted(liberty)

    return group, liberty

    



    # color = (board[row][col])
    # #print(color)
    # board_array = np.array(board)
    # #print(board_array)
    # #print(np.where(board_array == color))
    # #print(np.atleast_1d(board == color).nonzero())

    # #print(np.asarray(board_array == color).nonzero())
    # group = []
    # liberty = []
    # for idx1, item1 in enumerate(board):
    #     for idx2, item2 in enumerate(item1):
    #         if board[idx1][idx2] == color:
    #             group.append([idx1, idx2])

    # group_flat = sum(group, [])
    # print(group_flat)

    # count = [[x , group_flat.count(x)] for x in set(group_flat)]
    # print(count)

    # isolated = []
    # for item in count:
    #     if item[1] == 0:
    #         isolated +- item[0]

    # print("this coordinate is not adjacent to anything", isolated)

    # for item in group:
    #     if len(list(set(item) & set(isolated)))  > 0:
    #         group.remove(item)
    #         print('remove', item)

             
    # for idx1, item1 in enumerate(board):
    #     for idx2, item2 in enumerate(item1):
    #         if board[idx1][idx2] == color:
    #             if [idx1 - 1, idx2] not in liberty and idx1 != 0 and abs(board[idx1 -1][idx2]) != 1:
    #                 liberty.append([idx1 - 1, idx2])

    #             if idx1 < len(board) - 1:
    #                 if [idx1 + 1, idx2] not in liberty and abs(board[idx1 +1][idx2]) != 1:
    #                     liberty.append([idx1 + 1, idx2])

    #             if [idx1, idx2 - 1] not in liberty and idx2 != 0 and abs(board[idx1][idx2 -1]) != 1:
    #                 liberty.append([idx1, idx2 - 1])

    #             if idx2 < len(board[0]) - 1:
    #                 if [idx1, idx2 + 1] not in liberty and abs(board[idx1][idx2 + 1]) != 1:
    #                     liberty.append([idx1, idx2 + 1])

    # liberty = sorted(liberty)


    # return group, liberty

        

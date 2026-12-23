def W(arr, chr):
    for i in arr:
        if i != chr:
            return False
    return True
    

def gamestate(board):
    xw = (
        sum([W(i, 'X') for i in board]) +
        sum([W([board[j][i] for j in range(3)], 'X') for i in range(3)]) +
        W([board[i][i] for i in range(3)], 'X') +
        W([board[i][2-i] for i in range(3)], 'X')
    )
    ow = (
        sum([W(i, 'O') for i in board]) +
        sum([W([board[j][i] for j in range(3)], 'O') for i in range(3)]) +
        W([board[i][i] for i in range(3)], 'O') +
        W([board[i][2-i] for i in range(3)], 'O')
    )
    xt = sum([1 for i in board for j in i if j == 'X'])
    ot = sum([1 for i in board for j in i if j == 'O'])
    bt = sum([1 for i in board for j in i if j == ' '])
    if ot > xt:
        raise ValueError("Wrong turn order: O started")
    if xt - ot > 1:
        raise ValueError("Wrong turn order: X went twice")
    if xw and ow:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if xw and xt-ot != 1:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if ow and xt != ot:
        raise ValueError("Impossible board: game should have ended after the game was won")
    if xw or ow:
        return "win"
    if bt:
        return "ongoing"
    return "draw"

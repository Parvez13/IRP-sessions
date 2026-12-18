def happy_ladybugs(board):
    count = {}
    for color in board:
        count[color] = count.get(color, 0) + 1

    for color, value in count.items():
        if color != '_' and value == 1:
            return "NO"
    if '_' in count: #temporary parking space
        return "YES" # "AABB" , "ABAB" both same we need same colors beside 

    for i in range(len(board)):# If there is no empty space
        left_same = i > 0 and board[i] == board[i - 1]
        right_same = i < len(board) - 1 and board[i] == board[i + 1]
        if not (left_same or right_same):
            return "NO"

    return "YES"




print(happy_ladybugs("RBY_YBR"))
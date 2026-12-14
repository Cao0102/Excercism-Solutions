dx = [-1, -1, -1, 0, 1, 1, 1, 0]
dy = [-1, 0, 1, 1, 1, 0, -1, -1]

def tick(matrix):
    new_mat = []
    for i, lst in enumerate(matrix):
        new_mat.append([])
        for j in range(len(lst)):
            neighbors = sum(1 for d in range(8) if 0 <= i + dx[d] < len(matrix) and 0 <= j + dy[d] < len(lst) and matrix[i+dx[d]][j+dy[d]])
            new_mat[i].append(int(neighbors == 3 or matrix[i][j] and neighbors == 2))
    return new_mat

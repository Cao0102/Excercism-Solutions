dx = [0, -1, -1, -1, 0, 1, 1, 1]
dy = [-1, -1, 0, 1, 1, 1, 0, -1]

def annotate(garden):
    if not garden:
        return []
    common_sz = len(garden[0])
    for i, e in enumerate(garden):
        if len(e) != common_sz:
            raise ValueError("The board is invalid with current input.")
        for j, f in enumerate(e):
            if f not in {"*", " "}:
                raise ValueError("The board is invalid with current input.")
    for i, e in enumerate(garden):
        new = ""
        for j, f in enumerate(e):
            if f == '*':
                new += '*'
                continue
            k = 0
            for d in range(8):
                if i+dx[d] in range(len(garden)) \
                    and j+dy[d] in range(common_sz) \
                    and garden[i+dx[d]][j+dy[d]] == '*':
                    k += 1
            if k == 0:
                new += ' '
            else:
                new += str(k)
        garden[i] = new
    return garden
    
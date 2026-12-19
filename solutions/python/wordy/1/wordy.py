def answer(question):
    expr = question[8:-1]
    if not expr:
        raise ValueError("syntax error")
    expr = expr.replace("multiplied by", "*")
    expr = expr.replace("divided by", "/")
    expr = expr.replace("plus", "+")
    expr = expr.replace("minus", "-")
    tokens = expr.split(' ')
    for j, i in enumerate(tokens):
        if i not in {'+', '-', '*', '/'}:
            try:
                tokens[j] = int(i)
            except ValueError:
                raise ValueError("unknown operation")
    if len(tokens) % 2 == 0:
        raise ValueError("syntax error")
    for i in tokens[0::2]:
        if i in {'+', '-', '*', '/'}:
            raise ValueError("syntax error")
    for i in tokens[1::2]:
        if i not in {'+', '-', '*', '/'}:
            raise ValueError("syntax error")
    if len(tokens) == 1:
        return tokens[0]
    a, b, c = 0, 1, 2
    while c < len(tokens):
        if tokens[b] == '+':
            tokens[c] += tokens[a]
        if tokens[b] == '-':
            tokens[c] = tokens[a] - tokens[c]
        if tokens[b] == '*':
            tokens[c] *= tokens[a]
        if tokens[b] == '/':
            tokens[c] = tokens[a] / tokens[c]
        a += 2
        b += 2
        c += 2
    return tokens[-1]
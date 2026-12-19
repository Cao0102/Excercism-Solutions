match_pair = {'}':'{', ']':'[', ')':'('}
def is_paired(input_string):
    stack = []
    for i in input_string:
        if i not in {'[', ']', '{', '}', '(', ')'}:
            continue
        if i in {'{', '[', '('}:
            stack.append(i)
            continue 
        if not stack or stack[-1] != match_pair[i]:
            return False
        stack.pop()
    return not stack

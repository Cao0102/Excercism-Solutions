act = ["", "jump", "close your eyes", "double blink", "wink"]

def commands(binary_str):
    series = [act[i] for i, j in enumerate(binary_str) if j == '1' and i]
    if binary_str[0] == '1':
        return series
    else:
        return series[::-1]

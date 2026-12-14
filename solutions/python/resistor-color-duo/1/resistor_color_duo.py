mapped = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]

def value(colors):
    factor = 1
    res = 0
    for i in reversed(colors[:2]):
        res += factor*mapped.index(i)
        factor *= 10
    return res

mapped = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]

def label(colors):
    ans = (mapped.index(colors[0])*10 + mapped.index(colors[1])) * 10 ** mapped.index(colors[2])
    if ans < 1000:
        return str(ans) + " ohms"
    if ans < 1000000:
        return str(ans//1000) + " kiloohms"
    if ans < 1000000000:
        return str(ans//1000000) + " megaohms"
    return str(ans//1000000000) + " gigaohms"
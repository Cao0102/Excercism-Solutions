mapped = ["black", "brown", "red", "orange", "yellow", "green", "blue", "violet", "grey", "white"]
deri = {
    "grey":"±0.05%",
    "violet":"±0.1%",
    "blue":"±0.25%",
    "green":"±0.5%",
    "brown":"±1%",
    "red":"±2%",
    "gold":"±5%",
    "silver":"±10%",
}
levels = ["", "kilo", "mega", "giga"]

def resistor_label(colors):
    ans = 0
    fact = 1
    if len(colors) < 2:
        return "0 ohms"
    for i in reversed(colors[:-2]):
        ans += mapped.index(i) * fact
        fact *= 10
    ans *= 10 ** mapped.index(colors[-2])
    if ans == 0:
        return "0 ohms " + deri[colors[-1]]
    trl = 0
    while ans >= 1000:
        ans /= 1000
        trl += 1
    return (str(ans) if int(ans) != ans else str(int(ans))) + " " + levels[trl] + "ohms " + deri[colors[-1]]
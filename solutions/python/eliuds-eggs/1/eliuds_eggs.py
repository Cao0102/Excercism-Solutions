def egg_count(display_value):
    t = 0
    while display_value > 0:
        t += display_value & 1
        display_value >>= 1
    return t

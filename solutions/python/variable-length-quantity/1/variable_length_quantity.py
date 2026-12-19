def encode(numbers):
    ans = []
    for a in numbers:
        if a == 0:
            ans.append(0)
            continue
        arr = []
        while a > 0:
            arr.append(128 + (a & 127))
            a >>= 7
        arr[0] -= 128
        arr.reverse()
        for i in arr:
            ans.append(i)
    return ans

def decode(bytes_):
    ans = []
    a = 0
    for i, j in enumerate(bytes_):
        a = (a << 7) | (j & 127)
        if not (j & 128):
            ans.append(a)
            a = 0
    if bytes_ and (bytes_[-1] & 128):
        raise ValueError("incomplete sequence")
    return ans

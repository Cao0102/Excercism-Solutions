def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    for i in digits:
        if i not in range(input_base):
            raise ValueError("all digits must satisfy 0 <= d < input base") 
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    if not digits or digits == [0]*len(digits):
        return [0]
    btd = 0
    for i in range(len(digits)):
        btd += input_base ** (len(digits)-i-1) * digits[i]
    res = []
    while btd > 0:
        res.append(btd % output_base)
        btd = btd // output_base
    return res[::-1]
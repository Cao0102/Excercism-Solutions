def rows(letter):
    ans = []
    index = ord(letter) - ord('A') + 1
    for j in range(1, 2*index):
        i = 2*index-j if j > index else j
        cur_char = chr(i+ord('A')-1)
        ans.append(' '*(index-i)+('A' if i == 1 else cur_char+' '*(2*i-3)+cur_char)+' '*(index-i))
    return ans
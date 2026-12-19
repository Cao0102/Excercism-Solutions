def find_anagrams(word, candidates):
    word = word.lower()
    ans = []
    let = {}
    for i in word: let[i] = let.get(i, 0) + 1
    for i in candidates:
        if i.lower() == word.lower():
            continue
        dec = {}
        for j in i: dec[j.lower()] = dec.get(j.lower(), 0) + 1
        if dec == let:
            ans.append(i)
    return ans
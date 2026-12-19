alpha = "abcdefghijklmnopqrstuvwxyz"
num = "0123456789"

def encode(plain_text):
    a = [i for i in plain_text if i.lower() in alpha or i in num]
    for j, i in enumerate(a):
        if i.lower() in alpha: a[j] = alpha[-alpha.index(i.lower())-1].lower()
    for i in range(len(a)-len(a)%5, 0, -5):
        a.insert(i, ' ')
    return "".join(a).strip()

def decode(ciphered_text):
    a = [i for i in ciphered_text if i.lower() in alpha or i in num]
    for j, i in enumerate(a):
        if i.lower() in alpha: a[j] = alpha[-alpha.index(i.lower())+len(alpha)-1].lower()
    return "".join(a)

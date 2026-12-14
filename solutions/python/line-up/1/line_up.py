spc = [11, 12, 13]
nor = {1:"st", 2:"nd", 3:"rd"}

def line_up(name, i):
    suff = 'th' if i%100 in spc or i%10 not in nor else nor[i%10]
    return name + ", you are the " + str(i) + suff + " customer we serve today. Thank you!"

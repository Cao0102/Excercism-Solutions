def find(search_list, value):
    if not search_list or not (search_list[0] <= value <= search_list[-1]):
        raise ValueError("value not in array")
    l = 0
    r = len(search_list)-1
    while l < r:
        m = (l+r)//2
        if search_list[m] == value:
            return m
        if search_list[m] > value:
            r = m-1
        else:
            l = m+1
    if search_list[l] == value:
        return l
    raise ValueError("value not in array")
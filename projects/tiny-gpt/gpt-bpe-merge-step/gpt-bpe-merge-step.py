def merge_most_frequent(ids: list, new_id: int) -> tuple:
    """
    Returns (pair, new_ids): the most frequent neighbouring pair and the list with it merged.
    """
    pairs = {}
    res = []
    for i in range(len(ids)-1):
        pairs[(ids[i] , ids[i+1])] = 0
    for i in range(len(ids)-1):
        pairs[(ids[i] , ids[i+1])] += 1
    maxi = max(pairs , key=pairs.get)
    i = 0
    while i < len(ids):
        if i + 1 < len(ids) and (ids[i] , ids[i+1]) == maxi:
            res.append(new_id)
            i += 2
        else:
            res.append(ids[i])
            i += 1
    return (maxi , res)
    pass

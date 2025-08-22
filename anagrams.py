words = ["eat", "tea", "tan", "ate", "nat", "bat"]

def anagrams(words): 
    a = {}
    for i in words:
        key = tuple(sorted(i))
        if key not in a:
            a[key] = []
        a[key].append(i)
    return list(a.values())


print(anagrams(words))
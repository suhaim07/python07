n = [1,1,3,1,3,5,2,4,5,2,3,4,5,3,3,4,4,5]

def remove_duplicate(duplist):
    noduplist = []
    for ele in duplist:
        if ele not in noduplist:
            noduplist.append(ele)

    return noduplist


print(remove_duplicate(n))
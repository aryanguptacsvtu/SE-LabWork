def check(lst):
    for i in range(0,len(lst)):
        if lst[i]==None:
            print("empty")
        if lst[i] > 10:
            print(lst[i])

l = [1,2,None,15,7,None,20]
check(l)
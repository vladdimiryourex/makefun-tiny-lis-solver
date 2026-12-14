import bisect, glob
a = map(int, open(n:=glob.glob('/input/*')[0]).read().split()[1:])
r = open('/output/'+n[7:-2]+'out','w')
for n in a:
    t = []
    for e in map(next, [a]*n):t[(n:=bisect.bisect_left(t, e)):n + 1] = e,
    print(len(t), file=r)
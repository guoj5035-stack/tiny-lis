import glob, bisect
d=glob.glob('/i*/*')[0]
f=open(d.replace('in', 'out'), 'w')
for x in list(open(d))[2::2]:
 i=[]
 for s in map(int, x.split()):w=bisect.bisect(i, s-1);i[w:w+1]=s,
 print(len(i), file=f)
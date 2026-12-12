import glob, bisect
f=glob.glob('/i*/*')[0]
w=open(f.replace('in', 'out'), 'w')
for s in list(open(f))[2::2]:
 d=[]
 for x in map(int, s.split()):i=bisect.bisect(d, x-1);d[i:i+1]=x,
 print(len(d), file=w)
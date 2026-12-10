from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());s=''
for _ in[0]*next(a):
 t=[]
 for _ in[0]*next(a):x=next(a);i=bisect_left(t,x);t[i:i+1]=x,
 s+='%d\n'%len(t)
open('/output/'+f[:-2]+'out','w').write(s)

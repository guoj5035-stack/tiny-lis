from bisect import*
import os
n,=os.listdir('/input')
d=map(int,open('/input/'+n).read().split());o=''
for _ in[0]*next(d):
 t=[]
 for _ in[0]*next(d):i=bisect_left(t,x:=next(d));t[i:i+1]=x,
 o+='%d\n'%len(t)
open('/output/'+n[:-2]+'out','w').write(o)
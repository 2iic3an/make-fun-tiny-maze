import os
f=os.listdir('/input')[0];a=open('/input/'+f).read().split();o=[];i=1
for _ in range(int(a[0])):
 r,c=map(int,a[i:i+2]);g=''.join(a[i+2:i+2+r]);i+=2+r
 s=g.index('S');e=g.index('E');v={s:0};q=[s]
 for p in q:
  for d in-1,1,-c,c:
   x=p+d
   if 0<=x<len(g)and g[x]!='#'and x not in v and abs(x//c-p//c)+abs(x%c-p%c)<2:v[x]=v[p]+1;q+=x,
 o+=v.get(e,-1),
open('/output/'+f[:-2]+'out','w').write('\n'.join(map(str,o)))

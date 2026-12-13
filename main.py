import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split();o=[]
for _ in range(int(t[0])):
 r,c=map(int,t[1:3]);g='#'.join(t[3:r+3]);del t[1:r+3];c+=1
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if 0<=y<len(g)and g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.index('E'),-1)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
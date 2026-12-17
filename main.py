from os import getenv,listdir
d=getenv('MAKEFUN_INPUT_DIR','/input')
o=getenv('MAKEFUN_OUTPUT_DIR','/output')
f=listdir(d)[0]
L=open(d+'/'+f).read().split()
p=1
a=[]
for _ in range(int(L[0])):
 r,c=map(int,L[p:p+2]);p+=2
 g='#'.join(L[p:p+r]);p+=r;c+=1;g+='#'*c
 u=g.index('S');t=g.index('E')
 F=V={u};k=0
 while F and t not in F:
  F={y for x in F for y in(x-c,x+c,x-1,x+1)if g[y]!='#'and y not in V}
  V|=F;k+=1
 a+=[k*(t in F)or-1]
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,a)))

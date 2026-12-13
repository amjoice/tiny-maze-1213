from glob import*
f=glob('/input/*')[0]
a=open(f).read().split()[1:]
o=''
while a:
 R,C=map(int,a[:2]);g='#'.join(a[2:R+2])+'#'*-~C;a=a[R+2:];q=v={g.index('S')};e=g.index('E');d=0
 while q and e not in q:q={j for i in q for j in(i-1,i+1,i-C-1,i+C+1)if g[j]!='#'}-v;v|=q;d+=1
 o+=f'{d*(e in q)or-1}\n'
open('/output/'+f[7:-3]+'.out','w').write(o)

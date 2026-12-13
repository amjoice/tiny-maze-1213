from glob import*
f,=glob('/input/*')
_,*a=open(f).read().split()
w=open('/output/'+f[7:-3]+'.out','w')
while a:
 R,C=map(int,a[:2]);g='#'.join(a[2:R+2])+'##'*C;a=a[R+2:];q=v={g.index('S')};e=g.index('E');d=0
 while q and e not in q:q={i+x for i in q for x in(1,-1,-~C,~C)if g[i+x]!='#'}-v;v|=q;d+=1
 print(d*(e in q)or-1,file=w)
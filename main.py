import os
g=os.getenv;f='/'+os.listdir(p:=g('MAKEFUN_INPUT_DIR','/input'))[0];L,o=open(p+f).read().split()[1:],''
while L:
 r,w=map(int,L[:2]);w+=1;s='#'*w+'#'.join(L[2:2+r])+'#'*w;L=L[2+r:];e,d=s.index('E'),0;p=q={s.index('S')}
 while q and e not in q:p,q,d=q,{x+y for x in q for y in(-1,1,w,-w) if'#'<s[x+y]}-p-q,d+1
 o+=f'{d*(e in q)or-1}\n'
open(g('MAKEFUN_OUTPUT_DIR','/output')+f[:-2]+'out','w').write(o)
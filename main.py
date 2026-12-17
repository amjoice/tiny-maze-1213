import os,glob
G=os.getenv
f=glob.glob(G('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
L=open(f).read().split();i=1;o=''
for _ in[0]*int(L[0]):
 R,C=map(int,L[i:i+2]);i+=2;w=C+1
 g='#'*w+'#'.join(L[i:i+R])+'#'*w;i+=R
 e=g.index('E');v={g.index('S')};s=v;d=0
 while s and e not in s:
  s={n for p in s for n in(p-1,p+1,p-w,p+w)if g[n]!='#'}-v;v|=s;d+=1
 o+=str(d*(e in s)or-1)+'\n'
open(G('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.split('/')[-1][:-2]+'out','w').write(o)

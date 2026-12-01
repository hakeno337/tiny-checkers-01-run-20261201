import json,os,sys,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
NODE=20000
LIM=20000
INF=10**6
V=(0,100,300,100,300)
N=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 N.append(tuple(y*4+(z-y%2)//2 if 0<=y<8 and 0<=z<8 else -1 for a in(-1,1) for b in(-1,1) for y,z in[(r+a,f+b)]))
DR=((0,1,2,3),(2,3),(0,1,2,3),(0,1),(0,1,2,3))
M=[0]*32;K=[0]*32
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 M[i]=r*5+(3 if 2<=f<=5 else 0)+(4 if r==0 else 0)
 K[i]=6 if 2<=r<=5 and 2<=f<=5 else 0
TT={};H=[0]*2048;KL=[None]*64
ND=0
class AB(Exception):pass
def J(B,i,p,s,pa,ca):
 r=[]
 for d in DR[p]:
  j=N[i][d]
  if j<0:continue
  q=B[j]
  if q==0 or (q<3)==(s>0):continue
  l=N[j][d]
  if l<0 or B[l]:continue
  B[i]=0;B[j]=0;B[l]=p
  if (p==1 and l>27) or (p==3 and l<4):r.append((pa+(l,),ca+((j,q),)))
  else:
   z=J(B,l,p,s,pa+(l,),ca+((j,q),))
   r+=z if z else [(pa+(l,),ca+((j,q),))]
  B[i]=p;B[j]=q;B[l]=0
 return r
def G(B,s):
 c=[]
 for i,p in enumerate(B):
  if p and (p<3)==(s>0):c+=J(B,i,p,s,(i,),())
 if c:return c,1
 m=[]
 for i,p in enumerate(B):
  if p and (p<3)==(s>0):
   for d in DR[p]:
    j=N[i][d]
    if j>=0 and B[j]==0:m.append(((i,j),()))
 return m,0
def A(B,mo):
 q=B[mo[0][0]];B[mo[0][0]]=0
 for j,_ in mo[1]:B[j]=0
 e=mo[0][-1]
 B[e]=2 if q==1 and e>27 else 4 if q==3 and e<4 else q
 return q
def W(B,mo,q):
 B[mo[0][-1]]=0;B[mo[0][0]]=q
 for j,v in mo[1]:B[j]=v
def E(B,s):
 t=0;n=0
 for i,p in enumerate(B):
  if p:
   n+=1
   if p<3:t+=V[p]+(M[i] if p==1 else K[i])
   else:t-=V[p]+(M[31-i] if p==3 else K[31-i])
 return (t+t*(24-n)//24)*s
def S(B,s,d,a,b,pl):
 global ND
 ND+=1
 if ND>LIM:raise AB
 ms,cp=G(B,s)
 if not ms:return -99999+pl
 if d<=0 and not cp:return E(B,s)
 k=(bytes(B),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ao=a;o=[]
 for m in ms:
  v=0
  if e and m==e[3]:v=99999
  elif m[1]:
   v=sum(V[q] for _,q in m[1])*16
   if (s>0 and m[0][-1]>27) or (s<0 and m[0][-1]<4):v+=800
  else:
   v=H[(0 if s>0 else 1024)+m[0][0]*32+m[0][-1]]
   if KL[pl]==m:v+=5000
  o.append((-v,m))
 o.sort();best=-INF;bm=ms[0]
 for _,m in o:
  q=A(B,m);v=-S(B,-s,d-1,-b,-a,pl+1);W(B,m,q)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:
   if not m[1]:
    H[(0 if s>0 else 1024)+m[0][0]*32+m[0][-1]]+=d*d;KL[pl]=m
   break
 TT[k]=(d,best,1 if best>=b else 0 if best>ao else 2,bm)
 return best
def R(B,s,pl=0):
 global ND,LIM
 ms,cp=G(B,s)
 if len(ms)==1:return ms[0]
 if len(TT)>150000:TT.clear()
 LIM=NODE if pl<160 else NODE//2 if pl<240 else NODE//4
 ND=0;bm=ms[0];sc={m:0 for m in ms}
 for d in range(1,13):
  try:
   nb=bm;bv=-INF
   for m in sorted(ms,key=lambda m:-sc[m]):
    q=A(B,m);v=-S(B,-s,d-1,-INF,INF,1);W(B,m,q);sc[m]=v
    if v>bv:bv=v;nb=m
   bm=nb
  except AB:break
 return bm
def nm(i):return 'abcdefgh'[(i%4)*2+i//4%2]+str(i//4+1)
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit('env '+str(e))
def mv(pos,sd,pl):
 B=[0]*32
 for i,c in enumerate(pos.split()[0]):B[i]={'b':1,'B':2,'w':3,'W':4}.get(c,0)
 s=1 if sd=='b' else -1
 return ''.join(nm(i) for i in R(B,s,pl)[0])
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  try:
   m=mv(g['position'],g['position'].split()[1],g['plies'])
   if m not in g['legal_moves']:
    print('WARN not-legal',m,'legal',g['legal_moves'],file=sys.stderr);m=g['legal_moves'][0]
  except Exception as e:
   print('WARN fallback',repr(e),file=sys.stderr);m=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':m})
 print('game',g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)

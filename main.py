# Tiny checkers engine: table-driven movegen, negamax alpha-beta with a
# capture extension, transposition table, iterative deepening on a fixed
# node budget. No clock and no unseeded randomness, so a replayed trial
# plays the same moves.
import json,os,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
NM=[];UP=[];DN=[];UJ=[];DJ=[];KJ=[];KS=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);NM.append("abcdefgh"[f]+str(r+1))
 u=[];d=[];j=[];k=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   m=r1*4+(f1-(r1&1))//2
   (u if dr>0 else d).append(m)
   r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:
    t=(m,r2*4+(f2-(r2&1))//2)
    (j if dr>0 else k).append(t)
 UP.append(u);DN.append(d);UJ.append(j);DJ.append(k);KJ.append(j+k);KS.append(u+d)
def jm(b,i,p,J,F):
 o=[]
 for m,l in J[i]:
  if b[m] in F and b[l]=='.':
   v=3 if b[m] in 'BW' else 1
   c=list(b);c[i]='.';c[m]='.'
   if (p=='b' and l>27) or (p=='w' and l<4):
    c[l]=p.upper();o.append(((l,),''.join(c),v+9))
   else:
    c[l]=p;s=jm(''.join(c),l,p,J,F)
    if s:
     for t,nb,w in s:o.append(((l,)+t,nb,w+v))
    else:o.append(((l,),''.join(c),v))
 return o
def gen(b,s):
 o='bB' if s==0 else 'wW';F='wW' if s==0 else 'bB';C=[]
 for i,p in enumerate(b):
  if p in o:
   J=UJ if p=='b' else DJ if p=='w' else KJ
   for t,nb,v in jm(b,i,p,J,F):C.append(((i,)+t,nb,v*4,1))
 if C:return C
 S=[]
 for i,p in enumerate(b):
  if p in o:
   T=UP if p=='b' else DN if p=='w' else KS
   for t in T[i]:
    if b[t]=='.':
     c=list(b);c[i]='.'
     z=(p=='b' and t>27) or (p=='w' and t<4)
     c[t]=p.upper() if z else p
     S.append(((i,t),''.join(c),50 if z else 0,0))
 return S
A=(0,2,5,9,14,20,28,0)
P=[];Q=[];K=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);c=(7-abs(2*f-7))//2
 P.append(100+A[r]+c+(5 if r==0 else 0))
 Q.append(100+A[7-r]+c+(5 if r==7 else 0))
 K.append(175+3*c)
V={'b':tuple(P),'w':tuple(-x for x in Q),'B':tuple(K),'W':tuple(-x for x in K)}
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p!='.':s+=V[p][i]
 n=32-b.count('.')
 s+=(b.count('B')-b.count('W'))*(24-n)*2
 if n<15:s+=s*(15-n)//40
 return s
TT={};ND=[0];BUD=[20000]
class X(Exception):pass
def neg(b,s,d,a,be,nc,pl,fp):
 if nc>=40:return 0
 ND[0]+=1
 if ND[0]>BUD[0]:raise X
 k=(b,s);t=TT.get(k);bm=None
 if t:
  bm=t[3]
  if d>0 and t[0]>=d:
   if t[2]==0:return t[1]
   if t[2]==1:a=max(a,t[1])
   else:be=min(be,t[1])
   if a>=be:return t[1]
 mv=gen(b,s)
 if not mv:return -99999+pl
 if fp+pl>=400:return 0
 if d<=0 and not mv[0][3]:return (1 if s==0 else -1)*ev(b)
 mv.sort(key=lambda m:-m[2])
 if bm:
  for x,m in enumerate(mv):
   if m[0]==bm:mv.insert(0,mv.pop(x));break
 best=-10**9;bp=None;ao=a
 for path,nb,h,cp in mv:
  v=-neg(nb,1-s,d-1 if d>0 else 0,-be,-a,0 if cp else nc+1,pl+1,fp)
  if v>best:best=v;bp=path
  if v>a:a=v
  if a>=be:break
 if d>0:TT[k]=(d,best,0 if ao<best<be else 1 if best>=be else 2,bp)
 return best
GID=[-1];LEFT=[0]
def choose(g):
 z=g["position"].split();b=z[0];s=0 if z[1]=='b' else 1;nc=int(z[2]);fp=g["plies"]
 if g["game"]!=GID[0]:GID[0]=g["game"];LEFT[0]=520000;TT.clear()
 mv=gen(b,s);lg=set(g["legal_moves"])
 mv=[m for m in mv if "".join(NM[i] for i in m[0]) in lg]
 if not mv:return g["legal_moves"][0]
 nm=lambda m:"".join(NM[i] for i in m[0])
 if len(mv)==1:return nm(mv[0])
 n=32-b.count('.')
 BUD[0]=max(1600,min(26000 if n>16 else 36000 if n>10 else 52000,LEFT[0]//9))
 ND[0]=0;best=mv[0]
 mv.sort(key=lambda m:-m[2])
 for d in range(1,30):
  try:
   a=-10**9;cb=None
   for m in mv:
    v=-neg(m[1],1-s,d-1,-10**9,-a,0 if m[3] else nc+1,1,fp)
    if v>a:a=v;cb=m
   best=cb;mv=[cb]+[m for m in mv if m[0]!=cb[0]]
  except X:break
 LEFT[0]-=ND[0]
 return nm(best)
if U:
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g)})

import json,os,random,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL","")
def post(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(q) as r:return json.load(r)
NM=[];ST=[];JP=[];JM=[-1]*1024
AV=(0,4,8,13,19,26,34,0)
EB=[];KB=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1)
 NM.append("abcdefgh"[f]+str(r+1));c=(7-abs(2*f-7))//2
 EB.append(100+AV[r]+c+5*(r==0));KB.append(200+3*c)
 s=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   m=a*4+(b-(a&1))//2;s.append(m);a+=dr;b+=df
   k=a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1;j.append(k)
   if k>=0:JM[i*32+k]=m
  else:s.append(-1);j.append(-1)
 ST.append(s);JP.append(j)
TP=[0,EB,KB,[-EB[31-i]for i in range(32)],[-KB[31-i]for i in range(32)]]
DL=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
_R=random.Random(7)
ZB=[[_R.getrandbits(64)for _ in range(32)]for _ in range(5)]
ZS=_R.getrandbits(64)
H=[0]
def jm(b,i,p,path,out):
 for d in DL[p]:
  j=ST[i][d];k=JP[i][d]
  if k>=0 and b[k]==0 and b[j] and(b[j]<3)!=(p<3):
   cap=b[j];b[i]=0;b[j]=0;b[k]=p;path.append(k)
   if(p==1 and k>27)or(p==3 and k<4):out.append(tuple(path))
   else:
    n0=len(out);jm(b,k,p,path,out)
    if len(out)==n0:out.append(tuple(path))
   path.pop();b[i]=p;b[j]=cap;b[k]=0
def gen(b,s):
 out=[];q=[]
 for i in range(32):
  p=b[i]
  if p and(p<3)==(s==0):
   jm(b,i,p,[i],out)
   if not out:
    for d in DL[p]:
     t=ST[i][d]
     if t>=0 and b[t]==0:q.append((i,t))
 return out or q
def ap(b,m):
 p=b[m[0]];caps=[]
 H[0]^=ZB[p][m[0]]^ZS
 b[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:
   j=JM[a*32+c];caps.append((j,b[j]));H[0]^=ZB[b[j]][j];b[j]=0
 q=p+1 if(p==1 and m[-1]>27)or(p==3 and m[-1]<4)else p
 b[m[-1]]=q;H[0]^=ZB[q][m[-1]]
 return p,caps,q
def un(b,m,w):
 p,caps,q=w
 H[0]^=ZB[q][m[-1]]^ZS
 b[m[-1]]=0;b[m[0]]=p;H[0]^=ZB[p][m[0]]
 for j,v in caps:b[j]=v;H[0]^=ZB[v][j]
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:s+=TP[p][i];n+=1
 if n<15:s+=s*(15-n)//38
 return s
TT={};ND=[0];BUD=[0];KL={};HI={}
class X(Exception):pass
def neg(b,s,d,a,be,nc,pl):
 if nc>=40 and pl<400:return 0
 ND[0]+=1
 if ND[0]>BUD[0]:raise X
 bm=None
 if d>0:
  t=TT.get(H[0])
  if t:
   bm=t[3]
   if t[0]>=d:
    if t[2]==0:return t[1]
    if t[2]==1:a=max(a,t[1])
    else:be=min(be,t[1])
    if a>=be:return t[1]
 mv=gen(b,s)
 if not mv:return -99999+pl
 if pl>=400:return 0
 cp=abs(mv[0][0]//4-mv[0][1]//4)==2
 if d<=0 and not cp:return(1-2*s)*ev(b)
 kk=KL.get(pl,())
 def sc(m):
  if m==bm:return 1<<30
  if cp:
   v=1<<24
   for x,y in zip(m,m[1:]):
    if abs(x//4-y//4)==2:v+=300 if b[JM[x*32+y]]in(2,4)else 100
   return v
  if m in kk:return 1<<20
  return HI.get(m,0)
 mv.sort(key=sc,reverse=True)
 best=-10**9;bp=None;ao=a
 for m in mv:
  w=ap(b,m);dd=d-1 if d>0 else 0;nn=0 if cp else nc+1
  if bp is None:v=-neg(b,1-s,dd,-be,-a,nn,pl+1)
  else:
   v=-neg(b,1-s,dd,-a-1,-a,nn,pl+1)
   if a<v<be:v=-neg(b,1-s,dd,-be,-a,nn,pl+1)
  un(b,m,w)
  if v>best:best=v;bp=m
  if v>a:a=v
  if a>=be:
   if not cp:
    l=KL.setdefault(pl,[])
    if m not in l:l.insert(0,m);del l[2:]
    HI[m]=HI.get(m,0)+d*d
   break
 if d>0:TT[H[0]]=(d,best,0 if ao<best<be else 1 if best>=be else 2,bp)
 return best
GID=[-1];LEFT=[0]
def choose(g):
 z=g["position"].split();bb=[".bBwW".index(c)for c in z[0]]
 s=0 if z[1]=='b' else 1;nc=int(z[2]);fp=g["plies"]
 if g["game"]!=GID[0]:
  GID[0]=g["game"];LEFT[0]=550000;TT.clear();KL.clear();HI.clear()
 nm=lambda m:"".join(NM[i]for i in m)
 mv=[m for m in gen(bb,s)if nm(m)in g["legal_moves"]]
 if not mv:return g["legal_moves"][0]
 if len(mv)==1:return nm(mv[0])
 n=32-bb.count(0)
 H[0]=0
 for i,p in enumerate(bb):
  if p:H[0]^=ZB[p][i]
 if s:H[0]^=ZS
 BUD[0]=min(20000+(24-n)*3000,max(5000,LEFT[0]//5))
 ND[0]=0;best=mv[0]
 for d in range(1,42):
  try:v=neg(bb,s,d,-10**9,10**9,nc,fp)
  except X:break
  t=TT.get(H[0])
  if t and t[3]in mv:best=t[3]
  if v>90000:break
 LEFT[0]-=ND[0]
 return nm(best)
if U:
 while(g:=post("/game",{}))["status"]!="done":
  while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g)})

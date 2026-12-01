import os,json,urllib.request as u
NM=[chr(97+2*(i&3)+(i//4&1))+str(i//4+1)for i in range(32)]
D=[]
for i in range(32):
 r=i//4;c=2*(i&3)+(r&1);t=[]
 for dr,dc in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+dr;b=c+dc
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-(a&1))//2;a+=dr;b+=dc
   k=a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1
   t.append((dr,j,k))
  else:t.append((dr,-1,-1))
 D.append(t)
M={'.':0,'b':1,'B':2,'w':3,'W':4}
def J(b,i,p,s,pa,o):
 e=0
 for dr,j,k in D[i]:
  if j>=0 and k>=0 and b[j] and(b[j]<3)!=(s>0) and not b[k] and(p%2==0 or dr==s):
   e=1;q=b[j];b[i]=0;b[j]=0;b[k]=p;pa.append(k)
   if(s>0 and k//4==7)or(s<0 and k//4==0):o.append(pa[:])
   else:J(b,k,p,s,pa,o)
   pa.pop();b[k]=0;b[j]=q;b[i]=p
 if not e and len(pa)>1:o.append(pa[:])
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):J(b,i,p,s,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   for dr,j,k in D[i]:
    if j>=0 and not b[j] and(p%2==0 or dr==s):o.append([i,j])
 return o
def A(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:
   r=(a//4+c//4)//2;v=(2*(a&3)+(a//4&1)+2*(c&3)+(c//4&1))//2
   n[r*4+(v-(r&1))//2]=0
 if p%2 and((p<3 and m[-1]//4==7)or(p>2 and m[-1]//4==0)):p+=1
 n[m[-1]]=p
 return n
def E(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;c=2*(i&3)+(r&1);q=3-abs(2*c-7)//2;v=100 if p%2 else 175
   if p%2:
    v+=(r if p<3 else 7-r)*6+q*2
    if(p<3 and r==0)or(p>2 and r==7):v+=8
   else:v+=q*3
   t+=v if p<3 else -v
 z=abs(t)*(24-n)//40
 return(t+z if t>0 else t-z)*s
class X(Exception):pass
N=0;B=0;T={}
def W(b,m):
 v=0
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:
   r=(a//4+c//4)//2;w=(2*(a&3)+(a//4&1)+2*(c&3)+(c//4&1))//2
   q=b[r*4+(w-(r&1))//2];v+=100 if q%2 else 175
 if m[-1]//4 in(0,7):v+=40
 return v
def S(b,s,a,be,d,p):
 global N
 N+=1
 if N>B:raise X
 k=(bytes(b),s);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 ms=G(b,s)
 if not ms:return -10000+p
 if d<=0:
  cp=[m for m in ms if abs(m[0]//4-m[1]//4)==2]
  if not cp:return E(b,s)
  ms=cp
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 ms.sort(key=lambda m:-W(b,m))
 bs=-10**9;bm=None;ao=a
 for m in ms:
  v=-S(A(b,m),-s,-be,-ao,d-1,p+1)
  if v>bs:bs=v;bm=m
  if v>ao:ao=v
  if ao>=be:break
 T[k]=(d,0 if a<bs<be else 1 if bs>=be else 2,bs,bm)
 return bs
def CH(b,s):
 ms=G(b,s)
 if len(ms)==1:return ms[0]
 global N,B,T
 T={};N=0;n=sum(1 for x in b if x);B=4000+(24-n)*1200;bt=ms[0]
 for d in range(1,13):
  try:
   bs=-10**9;bm=None
   for m in ms:
    v=-S(A(b,m),-s,-10**9,10**9,d-1,1)
    if v>bs:bs=v;bm=m
   bt=bm
  except X:break
 return bt
V=os.environ['MAKEFUN_ENV_URL']
def P(h,o):
 q=u.Request(V+h,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(q))
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':break
  n=g['game']
  while g.get('status')=='your_move':
   z=g['position'];b=[M[c]for c in z[:32]];s=1 if z[33]=='b' else -1
   mv=''.join(NM[x]for x in CH(b,s))
   if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   g=P('/move',{'game':n,'move':mv})
if __name__=='__main__':main()

import json,os,urllib.request as U
F="abcdefgh"
S=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
D={s:i for i,s in enumerate(S)}
R=[i//4 for i in range(32)]
L=[(i%4)*2+(i//4)%2 for i in range(32)]
C={".":0,"b":1,"B":2,"w":3,"W":4}
def X(f,r):
 return r*4+(f-(r%2))//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
N=[]
for i in range(32):
 r=R[i];f=L[i];d=[]
 for a,b in((-1,1),(1,1),(-1,-1),(1,-1)):d.append((X(f+a,r+b),X(f+2*a,r+2*b)))
 N.append(d)
V=[[0]*32 for _ in range(5)]
for i in range(32):
 r=R[i];c=4 if i in(13,14,17,18)else 0
 V[1][i]=100+r*5+(6 if r==0 else 0)+c
 V[3][i]=-(100+(7-r)*5+(6 if r==7 else 0)+c)
 V[2][i]=300+c;V[4][i]=-(300+c)
G=100000;B=24000;T={};K=[[None,None] for _ in range(256)];O=[0]
class Lmt(Exception):pass
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:s+=V[p][i]
 return s
def jp(b,i,p,t,o,s):
 d=(0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)
 f=0
 for q in d:
  a,l=N[i][q]
  if l<0 or b[l]:continue
  x=b[a]
  if not x:continue
  if s==1 and x not in(3,4):continue
  if s==-1 and x not in(1,2):continue
  b[a]=0;b[l]=p;b[i]=0
  w=(p==1 and l>=28)or(p==3 and l<4)
  if w:o.append(t+(l,))
  elif not jp(b,l,p,t+(l,),o,s):o.append(t+(l,))
  b[i]=p;b[l]=0;b[a]=x;f=1
 return f
def gn(b,s):
 c=[];t=[]
 for i,p in enumerate(b):
  if not p:continue
  if s==1 and p not in(1,2):continue
  if s==-1 and p not in(3,4):continue
  n=len(c);jp(b,i,p,(i,),c,s)
  if len(c)==n:
   d=(0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)
   for q in d:
    a,_=N[i][q]
    if a>=0 and not b[a]:t.append((i,a))
 return c or t
def cp(m):return abs(R[m[1]]-R[m[0]])==2
def ap(b,t):
 p=b[t[0]];b[t[0]]=0;c=[]
 for k in range(1,len(t)):
  a,z=t[k-1],t[k]
  if abs(R[z]-R[a])==2:
   m=X((L[a]+L[z])//2,(R[a]+R[z])//2);c.append((m,b[m]));b[m]=0
 w=(p==1 and t[-1]>=28)or(p==3 and t[-1]<4)
 b[t[-1]]=2 if p==1 and w else 4 if p==3 and w else p
 return c,w,p
def un(b,t,c,w,p):
 b[t[-1]]=0
 for q,x in c:b[q]=x
 b[t[0]]=p
def sc(b,s,d,a,e,p,n):
 O[0]+=1
 if O[0]>B:raise Lmt
 if n>=40:return 0
 k=(bytes(b),s,n);y=T.get(k)
 if y and y[0]>=d:
  _,v,g,_=y
  if g==0:return v
  if g==1 and v>a:a=v
  elif g==2 and v<e:e=v
  if a>=e:return v
 m=gn(b,s)
 if not m:return -G+p
 if d<=0:
  v=ev(b)*s
  if d<=-32:return v
  if v>=e:return e
  if v>a:a=v
  if not cp(m[0]):return a
  for z in m:
   c,w,q=ap(b,z)
   try:v=-sc(b,-s,d-1,-e,-a,p+1,0)
   finally:un(b,z,c,w,q)
   if v>a:
    a=v
    if a>=e:break
  return a
 y2=y[3]if y else None;km=K[p]if p<256 else(None,None)
 m.sort(key=lambda z:(0,0)if z==y2 else(1,-len(z))if cp(z)else(2,0)if z==km[0]else(3,0)if z==km[1]else(4,0))
 v=-10**9;bm=None;oa=a
 for z in m:
  c,w,q=ap(b,z)
  try:v2=-sc(b,-s,d-1,-e,-a,p+1,0 if c else n+1)
  finally:un(b,z,c,w,q)
  if v2>v:
   v=v2;bm=z
   if v>a:
    a=v
    if a>=e:
     if not cp(z) and p<256 and K[p][0]!=z:K[p][1]=K[p][0];K[p][0]=z
     break
 T[k]=(d,v,2 if v<=oa else 1 if v>=e else 0,bm)
 return v
def rt(b,s,d,n,m):
 a=-10**9;o=[]
 for z in m:
  c,w,q=ap(b,z)
  try:v=-sc(b,-s,d-1,-10**9,-a,1,0 if c else n+1)
  finally:un(b,z,c,w,q)
  o.append((v,z))
  if v>a:a=v
 o.sort(key=lambda t:-t[0])
 return o
def ch(b,s,n,m):
 if len(m)==1:return m[0]
 m=sorted(m,key=lambda z:(not cp(z),-len(z)))
 O[0]=0;best=m[0];d=1
 while d<=64:
  try:o=rt(b,s,d,n,m)
  except Lmt:break
  best=o[0][1]
  if abs(o[0][0])>G-1000:break
  m=[z for _,z in o];d+=1
 return best
def ps(t):
 w=t.split();return[[C[x]for x in w[0]],1 if w[1]=="b" else-1,int(w[2])if len(w)>2 else 0]
def pm(v):return tuple(D[v[i:i+2]]for i in range(0,len(v),2))
def ms(t):return"".join(S[i]for i in t)
E=os.environ["MAKEFUN_ENV_URL"]
def po(p,y):
 q=U.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q)as r:return json.load(r)
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,n=ps(g["position"]);l=g["legal_moves"]
  if not l:break
  v=l[0]if len(l)==1 else ms(ch(b,s,n,[pm(x)for x in l]))
  g=po("/move",{"game":g["game"],"move":v})

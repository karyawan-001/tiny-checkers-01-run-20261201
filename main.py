import json,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit("no env")
G=8000;M=100000
F=lambda s:(s&3)*2+(s>>2&1)
A=[-1]*128;J=[-1]*128
for s in range(32):
 for d in range(4):
  r=(s>>2)+(1,1,-1,-1)[d];f=F(s)+(-1,1,-1,1)[d]
  if 0<=r<8 and 0<=f<8:A[s*4+d]=r*4+(f>>1)
  r+=(1,1,-1,-1)[d];f+=(-1,1,-1,1)[d]
  if 0<=r<8 and 0<=f<8:J[s*4+d]=r*4+(f>>1)
P=[0]*32;T=[0]*32
for s in range(32):
 r=s>>2;f=F(s)
 P[s]=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 T[s]=3*(min(f,7-f)+min(r,7-r))-6
def j(a,q,k,o,t,v,f,c,z):
 b=False
 for d in range(0 if k else f,4 if k else f+2):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=A[q*4+d]
  if not t>>m&1:continue
  b=True;x=1<<m;w=v|x
  if not k and c>>l&1:z.append((a|l<<5|1024,w))
  else:j(a,l,k,o&~x,t&~x,w,f,c,z)
 if not b and v:z.append((a|q<<5,v))
def g(B,W,K,S):
 n=(B,W)[S];t=(W,B)[S];o=n|t;c=(4026531840,15)[S];f=(0,2)[S];z=[];m=n
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;j(q,q,K>>q&1,o&~l,t,0,f,c,z)
 if z:return z
 m=n
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1
  for d in range(0 if k else f,4 if k else f+2):
   w=A[q*4+d]
   if w>=0 and not o>>w&1:z.append((q|w<<5|(1024 if not k and c>>w&1 else 0),0))
 return z
def e(B,W,K,S):
 a=b=0
 for m,h in((B,1),(W,-1)):
  while m:
   l=m&-m;s=l.bit_length()-1;m^=l;q=s if h>0 else 31-s
   if K>>s&1:a+=130*h;b+=T[q]*h
   else:a+=100*h;b+=P[q]*h
 c=(B|W).bit_count();a+=b+a*(24-c)//96
 return a if not S else -a
D={};Y=[0]*256;H=[0]*2048;N=0;L=0;Z=False
def s(B,W,K,S,Q,d,a,b,p):
 global N,Z
 N+=1
 if L and N>=L:Z=True;return 0
 if Q>=40:return 0
 m=g(B,W,K,S)
 if not m:return -M+p
 w=m[0][1]!=0
 if p>=128 or d<=0 and not w:return e(B,W,K,S)+len(m)*3-Q
 k=(B,W,K,S,Q);y=D.get(k);t=-1
 if y and y[1]>=d:
  v=y[0]
  if y[2]==1:return v
  if y[2]==2 and v>=b:return v
  if y[2]==3 and v<=a:return v
  t=y[3]
 def o(z):
  x,c=z;v=0
  if x==t:v+=1000000
  if c:v+=1000+c.bit_count()*100+(50 if K&c else 0)
  elif x in(Y[p*2],Y[p*2+1]):v+=500
  else:v+=H[S*1024+x&1023]
  if x&1024:v+=40
  return -v
 m.sort(key=o)
 a0=a;w2=-M-1;u=m[0][0];v=m[0][1]
 for x,c in m:
  f=x&31;t=x>>5&31;r=x&1024;h=K>>f&1
  if not S:nB=B&~(1<<f)|1<<t;nW=W&~c
  else:nW=W&~(1<<f)|1<<t;nB=B&~c
  nK=K&~(1<<f)&~c|(1<<t if h or r else 0)
  w3=-s(nB,nW,nK,S^1,0 if c else Q+1,d-1,-b,-a,p+1)
  if Z:return 0
  if w3>w2:w2=w3;u=x;v=c
  if w3>a:a=w3
  if a>=b:
   if not c and not r:
    if Y[p*2]!=x:Y[p*2+1]=Y[p*2];Y[p*2]=x
    H[S*1024+x&1023]+=d*d+1
   break
 if abs(w2)<M-128:D[k]=(w2,d,3 if w2<=a0 else 2 if w2>=b else 1,u,v)
 return w2
def C(B,W,K,S,Q,R):
 global N,L,Z
 V={x[0]:0 for x in R};b=R[0];d=1
 while d<=64:
  N=0;Z=False;L=0 if d==1 else G
  R.sort(key=lambda z:-V.get(z[0],0))
  a=-M-1;c=None;w=-M-1
  for x,v,t in R:
   f=x&31;h=x>>5&31;r=x&1024;k=K>>f&1
   if not S:nB=B&~(1<<f)|1<<h;nW=W&~v
   else:nW=W&~(1<<f)|1<<h;nB=B&~v
   nK=K&~(1<<f)&~v|(1<<h if k or r else 0)
   y=-s(nB,nW,nK,S^1,0 if v else Q+1,d-1,-M-1,-a,1)
   if Z:break
   V[x]=y
   if y>w:w=y;c=(x,v,t)
   if y>a:a=y
  if Z:break
  if c:b=c
  if w>=M-128:break
  d+=1
 return b[2]
def V(t):
 q,w,i=t.split();B=W=K=0
 for n,ch in enumerate(q):
  z=1<<n
  if ch in "bB":B|=z
  if ch in "wW":W|=z
  if ch in "BW":K|=z
 return B,W,K,w!="b",int(i)
def I(t,K,S):
 q=[(ord(t[i])-97>>1)+(int(t[i+1])-1)*4 for i in range(0,len(t),2)]
 c=0
 for a,b in zip(q,q[1:]):
  if abs((a>>2)-(b>>2))==2:c|=1<<((a>>2)+(b>>2))//2*4+((F(a)+F(b))//2>>1)
 f=q[0];h=q[-1];k=K>>f&1
 return (f|h<<5|(1024 if not k and (h>=28 if not S else h<4) else 0),c,t)
def O(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return json.load(r)
 except u.HTTPError as e:sys.exit(e)
while True:
 E=O("/game",{})
 if E["status"]=="done":break
 while E["status"]=="your_move":
  B,W,K,S,Q=V(E["position"]);V3=E["legal_moves"]
  v=V3[0] if len(V3)==1 else C(B,W,K,S,Q,[I(t,K,S) for t in V3])
  E=O("/move",{"game":E["game"],"move":v})
 D.clear()

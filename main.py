import json,os,urllib.request as r
E=os.environ.get("MAKEFUN_ENV_URL")
if not E:raise SystemExit(1)
F="abcdefgh"
S=[];J=[]
for q in range(32):
 a,b=q//4,(q%4)*2+(q//4)%2;s=[];j=[]
 for c,d in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=a+c,b+d;X,Y=a+2*c,b+2*d
  s.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  j.append(X*4+Y//2 if 0<=X<8 and 0<=Y<8 else -1)
 S.append(s);J.append(j)
R=[(7-q//4)*4+q%4 for q in range(32)]
A=(6,6,6,6,2,2,2,2,1,1,1,1,2,3,3,2,3,4,4,3,5,6,6,5,8,9,9,8,14,15,15,14)
K=(0,0,0,0,0,1,1,0,0,2,2,0,1,3,3,1,1,3,3,1,0,2,2,0,0,1,1,0,0,0,0,0)
T={};L={};H={};N=6000;n=[0]
class X(Exception):pass
def D_(p,w):return (0,1,2,3) if p%2==0 else ((0,1) if w==0 else (2,3))
def C(b,w,q,p,a,c,o):
 f=0
 for i in D_(p,w):
  m=S[q][i];l=J[q][i]
  if l>=0 and b[l]==0 and b[m] and (p<=2)!=(b[m]<=2):
   if p%2==1 and ((w==0 and l>=28)or(w==1 and l<4)):
    o.append((tuple(a+[l]),tuple(c+[m])));f=1;continue
   t=b[m];b[m]=0;b[q]=0;b[l]=p;C(b,w,l,p,a+[l],c+[m],o);b[m]=t;b[q]=p;b[l]=0;f=1
 if not f and c:o.append((tuple(a),tuple(c)))
def G(b,w):
 o=[];u=[]
 for q in range(32):
  p=b[q]
  if p and (p<=2)==(w==0):
   C(b,w,q,p,[q],[],o)
   if not o:
    for i in D_(p,w):
     t=S[q][i]
     if t>=0 and b[t]==0:u.append(((q,t),()))
 return o or u
def Y(b,m):
 p=b[m[0][0]];x=b[:];x[m[0][0]]=0
 for c in m[1]:x[c]=0
 l=m[0][-1]
 if (p==1 and l>=28)or(p==3 and l<4):p+=1
 x[l]=p;return x
def V(b):
 s=0
 for q in range(32):
  p=b[q]
  if p:s+=(100,165,-100,-165)[p-1]+(A[q],K[q],-A[R[q]],-K[R[q]])[p-1]
 return s
def O(m,t,y,b):
 def k(v):
  s=100000 if v==t else 0
  s+=sum(165 if b[c]%2==0 else 100 for c in v[1])+len(v[1])*100
  s+=H.get((v[0][0],v[0][-1]),0)
  if L.get(y) and v in L[y]:s+=500
  return -s
 return sorted(m,key=k)
def D(b,w,d,a,e,y,c):
 n[0]+=1
 if n[0]&1023==0 and n[0]>N:raise X
 if c>=40:return 0
 k=(bytes(b),w,c if c>=25 else 0);t=T.get(k);v=None
 if t:
  v=t[3]
  if t[0]>=d:
   f,z=t[1],t[2]
   if z>99000:z-=y
   elif z<-99000:z+=y
   if f==0:return z
   if f==1 and z<=a:return z
   if f==2 and z>=e:return z
 m=G(b,w)
 if not m:return -100000+y
 if d<=0:return Q(b,w,a,e,y,c,0)
 m=O(m,v,y,b);B=-10**6;Mv=m[0];x=a
 for i,vv in enumerate(m):
  u=Y(b,vv);g=0 if vv[1] else c+1
  if i==0:r=-D(u,1-w,d-1,-e,-x,y+1,g)
  else:
   q=0
   if d>=3 and not vv[1] and i>=4:q=1 if i<10 else 2
   if q:
    r=-D(u,1-w,d-1-q,-x-1,-x,y+1,g)
    if x<r<e:r=-D(u,1-w,d-1,-e,-x,y+1,g)
   else:
    r=-D(u,1-w,d-1,-x-1,-x,y+1,g)
    if x<r<e:r=-D(u,1-w,d-1,-e,-x,y+1,g)
  if r>B:B=r;Mv=vv
  if r>x:x=r
  if x>=e:
   l=L.setdefault(y,[])
   if vv not in l:l.insert(0,vv);del l[2:]
   H[(vv[0][0],vv[0][-1])]=H.get((vv[0][0],vv[0][-1]),0)+d*d
   break
 f=1 if B<=a else 2 if B>=e else 0
 if len(T)>200000:T.clear()
 z=B
 if z>99000:z+=y
 elif z<-99000:z-=y
 T[k]=(d,f,z,Mv);return B
def Q(b,w,a,e,y,c,q):
 n[0]+=1
 if n[0]&1023==0 and n[0]>N:raise X
 if c>=40:return 0
 o=[]
 for s in range(32):
  p=b[s]
  if p and (p<=2)==(w==0):C(b,w,s,p,[s],[],o)
 if not o or q>12:
  v=V(b);return v if w==0 else -v
 o.sort(key=lambda v:-len(v[1]))
 for v in o:
  r=-Q(Y(b,v),1-w,-e,-a,y+1,0,q+1)
  if r>=e:return e
  if r>a:a=r
 return a
def P(s):
 f=s.split();b=[".bBwW".index(c) for c in f[0]]
 return b,0 if f[1]=='b' else 1,int(f[2])
def W(m):return "".join(F[(q%4)*2+(q//4)%2]+str(q//4+1) for q in m[0])
def Z(s,l):
 b,w,c=P(s);d=G(b,w);o={W(v):v for v in d}
 if set(o)!=set(l):return max(l,key=lambda v:(len(v)//2,v))
 v=d[0];n[0]=0
 try:
  for h in range(1,12):
   r=D(b,w,h,-10**6,10**6,0,c)
   t=T.get((bytes(b),w,c if c>=25 else 0))
   if t and t[3]:v=t[3]
   if r>99000:break
 except X:pass
 return W(v)
def U(p,y):
 q=r.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as s:return json.load(s)
 except Exception as e:raise SystemExit(e)
if __name__=="__main__":
 while 1:
  g=U("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:m=Z(g["position"],g["legal_moves"])
   except Exception:m=g["legal_moves"][0]
   g=U("/move",{"game":g["game"],"move":m})

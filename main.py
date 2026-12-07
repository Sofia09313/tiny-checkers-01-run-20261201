import json as j,os as o,sys as s
from urllib.request import Request as R,urlopen as U
E=o.environ.get("MAKEFUN_ENV_URL") or s.exit()
F="abcdefgh"
K=[i//4 for i in range(32)]
L=[(i%4)*2+K[i]%2 for i in range(32)]
N=[F[L[i]]+str(K[i]+1) for i in range(32)]
M=[100+6*K[i]+(4 if 2<=L[i]<=5 else 0)+(10 if K[i]==0 else 0) for i in range(32)]
G=[182-2*abs(2*L[i]-7)-2*abs(2*K[i]-7) for i in range(32)]
V=[[0]*32,M,G,[-x for x in M[::-1]],[-x for x in G[::-1]]]
T={}
C=[0]
LIM=10000
class A(Exception):pass
def v(b):return sum(V[p][i] for i,p in enumerate(b) if p)
def c(b,d,i,p,t,h,o):
 e=K[i]&1;n=0
 for m,l,g in((3+e,7,0),(4+e,9,1),(-5+e,-9,2),(-4+e,-7,3)):
  if p&1 and((d==0 and g>1)or(d==1 and g<2)):continue
  if(g==0 and(L[i]<2 or K[i]>5))or(g==1 and(L[i]>5 or K[i]>5))or(g==2 and(L[i]<2 or K[i]<2))or(g==3 and(L[i]>5 or K[i]<2)):continue
  q=b[i+m]
  if q and(q-1)//2!=d and not b[i+l]:
   n=1;b[i+m]=0;b[i]=0
   if p&1 and((d==0 and K[i+l]==7)or(d==1 and K[i+l]==0)):
    b[i+l]=p+1;o.append((t+((i+l),),h+((i+m,q),)))
   else:
    b[i+l]=p;c(b,d,i+l,p,t+((i+l),),h+((i+m,q),),o)
   b[i+l]=0;b[i+m]=q;b[i]=p
 if len(t)>1 and not n:o.append((t,h))
def w(b,d):
 o=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==d:c(b,d,i,p,(i,),(),o)
 return o
def g(b,d):
 o=w(b,d)
 if o:return o
 for i,p in enumerate(b):
  if p and(p-1)//2==d:
   e=K[i]&1
   for t,g in((3+e,0),(4+e,1),(-5+e,2),(-4+e,3)):
    if p&1 and((d==0 and g>1)or(d==1 and g<2)):continue
    if(g==0 and(L[i]<1 or K[i]>6))or(g==1 and(L[i]>6 or K[i]>6))or(g==2 and(L[i]<1 or K[i]<1))or(g==3 and(L[i]>6 or K[i]<1)):continue
    if not b[i+t]:
     o.append(((i,i+t),()))
 return o
def y(b,m):
 t,h=m;p=b[t[0]];b[t[0]]=0
 for q,_ in h:b[q]=0
 q=p+1 if p&1 and((p<3 and K[t[-1]]==7)or(p>2 and K[t[-1]]==0))else p
 b[t[-1]]=q
 return p,h
def z(b,m,p,h):
 t,_=m;b[t[-1]]=0;b[t[0]]=p
 for q,r in h:b[q]=r
def f(b,d,e,a,k,y_):
 C[0]+=1
 if C[0]>LIM:raise A
 x=(bytes(b),d);n=T.get(x);t=None
 if n:
  t=n[3]
  if n[0]>=e:
   if n[2]==0:return n[1]
   if n[2]==1 and n[1]>a:a=n[1]
   if n[2]==2 and n[1]<k:k=n[1]
   if a>=k:return n[1]
 if e<=0:
  m=w(b,d)
  if not m:
   m=g(b,d)
   if not m:return -9999+y_
   r=v(b)+4 if d==0 else -v(b)+4;T[x]=(e,r,0,None);return r
 else:
  m=g(b,d)
  if not m:return -9999+y_
 m.sort(key=lambda q:(q!=t,-len(q[1]),q[0][-1] in(28,29,30,31,0,1,2,3)))
 u=-100000;B=None;l=0;a0=a
 for q in m:
  p,h=y(b,q)
  r=-f(b,1-d,e-1,-k,-a,y_+1)
  z(b,q,p,h)
  if r>u:u=r;B=q
  if r>a:a=r
  if a>=k:break
 l=2 if u<=a0 else 1 if u>=k else 0
 T[x]=(e,u,l,B)
 return u
def h(b,d):
 m=g(b,d)
 if len(m)==1:return m[0]
 m.sort(key=lambda q:(-len(q[1]),q[0][-1] in(28,29,30,31,0,1,2,3)))
 B=None;C[0]=0;T.clear()
 for e in range(1,11):
  try:
   r=None;u=-100000;a=-100000
   for q in m:
    p,h=y(b,q);x=-f(b,1-d,e-1,-100000,-a,1);z(b,q,p,h)
    if x>u:u=x;r=q
    if x>a:a=x
   B=r;m.remove(r);m.insert(0,r)
  except A:break
 return B or m[0]
def P(p,y):
 q=R(E+p,data=j.dumps(y).encode(),headers={"content-type":"application/json"})
 with U(q) as r:return j.load(r)
def Q(p):
 q=p.split();z={".":0,"b":1,"B":2,"w":3,"W":4}
 return [z[c] for c in q[0]],0 if q[1]=="b" else 1
while True:
 a=P("/game",{})
 if a["status"]=="done":break
 while a["status"]=="your_move":
  b,d=Q(a["position"]);m=h(b,d);u="".join(N[x] for x in m[0])
  a=P("/move",{"game":a["game"],"move":u if u in a["legal_moves"] else a["legal_moves"][0]})
 print(f"game {a['game']}: {a['outcome']} by {a['reason']}",file=s.stderr)
print(f"done: {a.get('wins')} won, {a.get('draws')} drawn, {a.get('losses')} lost",file=s.stderr)

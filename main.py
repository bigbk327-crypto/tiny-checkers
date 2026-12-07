import json,os,urllib.request as U
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  dr=1 if d<2 else -1;df=-1 if d%2==0 else 1
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   S[s][d]=r1*4+(f1>>1)
   r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:J[s][d]=r2*4+(f2>>1)
MP=tuple(ord(c)-40 for c in '.11.)++)+--+-11-15517;;7AEEA((((')
KP=tuple(ord(c)-50 for c in '.00.044006601771177106600440.00.')
def dirs(p):
 return (0,1,2,3) if p&3==2 else ((0,1) if p<5 else (2,3))
def cr(p,t,c):
 return p&3==1 and (t>=28 if c==0 else t<4)
def jumps(b,s,p,path,cap,out):
 c=p>>2;anyj=False
 for d in dirs(p):
  l=J[s][d]
  if l<0 or b[l]:continue
  m=S[s][d];mp=b[m]
  if not mp or mp>>2==c:continue
  anyj=True;b[m]=0;path.append(l);cap.append(m)
  if cr(p,l,c):out.append((tuple(path),tuple(cap),True))
  else:jumps(b,l,p,path,cap,out)
  cap.pop();path.pop();b[m]=mp
 if not anyj and cap:out.append((tuple(path),tuple(cap),False))
def legal(b,side):
 out=[]
 for s in range(32):
  p=b[s]
  if p and p>>2==side:
   b[s]=0;jumps(b,s,p,[s],[],out);b[s]=p
 if out:return out
 for s in range(32):
  p=b[s]
  if p and p>>2==side:
   for d in dirs(p):
    t=S[s][d]
    if t>=0 and not b[t]:out.append(((s,t),(),cr(p,t,side)))
 return out
def apply(b,m):
 path,cap,crn=m;p=b[path[0]];b[path[0]]=0
 for s in cap:b[s]=0
 if crn:p+=1
 b[path[-1]]=p
 return 0 if cap else 1
def ev(b):
 sc=0;mb=0
 for s in range(32):
  p=b[s]
  if p==1:sc+=100+MP[s]
  elif p==2:sc+=300+KP[s]
  elif p==5:sc-=100+MP[31-s]
  elif p==6:sc-=300+KP[31-s]
  if p:
   for d in dirs(p):
    u=S[s][d]
    if u>=0 and not b[u]:mb+=1 if p<5 else -1
 return sc+3*mb
TT={};ND=[0];CAP=[0]
class Stop(Exception):pass
def order(b,ms,tm):
 return sorted(ms,key=lambda m:-((10**6 if m==tm else 0)+(50000 if m[2] else 0)+sum(3000 if b[s]&3==2 else 1000 for s in m[1])))
def qs(b,side,q,a,be,qd):
 ND[0]+=1
 if ND[0]>CAP[0]:raise Stop
 if q>=40:return 0
 ms=legal(b,side)
 if not ms:return -100000
 e=ev(b) if side==0 else -ev(b)
 if ms[0][1]:
  if qd<=0:return e
  best=-10**7
  for m in order(b,ms,None):
   c=b[:];apply(c,m)
   v=-qs(c,side^1,0,-be,-a,qd-1)
   if v>best:best=v
   if v>a:a=v
   if a>=be:break
  return best
 return e
def search(b,side,q,dep,a,be,ply):
 if q>=40:return 0
 if dep<=0:return qs(b,side,q,a,be,14)
 ND[0]+=1
 if ND[0]>CAP[0]:raise Stop
 key=(bytes(b),side,q);hit=TT.get(key);tm=None
 if hit:
  hd,hv,hf,hm=hit
  if hd>=dep:
   if hf==0:return hv
   if hf==1 and hv>a:a=hv
   elif hf==2 and hv<be:be=hv
   if a>=be:return hv
  tm=hm
 ms=legal(b,side)
 if not ms:return -100000+ply
 a0=a;best=-10**7;bm=None
 for m in order(b,ms,tm):
  c=b[:];dq=apply(c,m)
  v=-search(c,side^1,0 if dq==0 else q+1,dep-1,-be,-a,ply+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 TT[key]=(dep,best,0 if a0<best<be else (1 if best>=be else 2),bm)
 return best
def choose(pos):
 f=pos.split();b=[{'.':0,'b':1,'B':2,'w':5,'W':6}[c] for c in f[0]];side=0 if f[1]=='b' else 1;q=int(f[2]) if len(f)>2 else 0
 ms=legal(b,side)
 if len(ms)==1:m=ms[0]
 else:
  CAP[0]=5000 if q>=32 else 8000 if q>=24 else 12000 if q>=16 else 16000
  ND[0]=0;best=ms[0];dep=2
  while dep<=22:
   try:
    a=-10**7;bv=-10**7;bm=None
    hit=TT.get((bytes(b),side,q));tm=hit[3] if hit else None
    for m in order(b,ms,tm):
     c=b[:];dq=apply(c,m);ND[0]+=1
     v=-search(c,side^1,0 if dq==0 else q+1,dep-1,-10**7,-a,1)
     if v>bv:bv=v;bm=m
     if v>a:a=v
    best=bm
   except Stop:break
   if ND[0]>CAP[0]:break
   dep+=1
  m=best
 return ''.join('abcdefgh'[(s&3)*2+(s>>2&1)]+str(s//4+1) for s in m[0])
def post(path,body):
 req=U.Request(os.environ['MAKEFUN_ENV_URL']+path,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 with U.urlopen(req) as r:return json.load(r)
def main():
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   mv=choose(g['position'])
   if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()

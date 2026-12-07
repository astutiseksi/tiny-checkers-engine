import os,urllib.request,json
U=os.environ['MAKEFUN_ENV_URL']
BUD=10000
TT={}
N=[0]
PM=[0,0,0,0,2,2,2,2,4,5,5,4,6,8,8,6,9,12,12,9,12,16,16,12,15,20,20,15,0,0,0,0]
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
def sq(r,f):return r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else -1
def jp(b,s,i,pa,cp):
 r=i//4;f=2*(i%4)+(r&1);p=b[i];o=[]
 for dr in(1,-1):
  for df in(1,-1):
   if abs(p)==1 and dr!=s:continue
   m=sq(r+dr,f+df);l=sq(r+2*dr,f+2*df)
   if m>=0 and l>=0 and b[m]*s<0 and not b[l]:
    v=b[m];b[m]=0;b[i]=0;b[l]=p
    if abs(p)==1 and(l//4==7 if s>0 else l//4==0):o.append((pa+[l],cp+(m,)))
    else:
     q=jp(b,s,l,pa+[l],cp+(m,));o+=q or[(pa+[l],cp+(m,))]
    b[m]=v;b[i]=p;b[l]=0
 return o
def gen(b,s):
 j=[]
 for i,p in enumerate(b):
  if p*s>0:j+=jp(b,s,i,[i],())
 if j:return j
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   r=i//4;f=2*(i%4)+(r&1)
   for dr in(1,-1):
    if abs(p)==1 and dr!=s:continue
    for df in(1,-1):
     t=sq(r+dr,f+df)
     if t>=0 and not b[t]:m.append(([i,t],()))
 return m
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for c in m[1]:b[c]=0
 if abs(p)==1 and(m[0][-1]//4==7 or m[0][-1]//4==0):p*=2
 b[m[0][-1]]=p
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]
  elif p==2:t+=300
  elif p==-1:t-=100+PM[31-i]
  elif p==-2:t-=300
 return t*s
class X(Exception):pass
def sr(b,s,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise X
 if nc>=40 or pl>=400:return 0
 ms=gen(b,s)
 if not ms:return-100000+pl
 if d<=0 and not ms[0][1]:return ev(b,s)
 k=(tuple(b),s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==-1 and e[1]<=a:return e[1]
  bm=e[3]
 ms.sort(key=lambda m:(m==bm,sum(300 if abs(b[c])==2 else 100 for c in m[1])),reverse=True)
 v=-10**9;lo=a
 for m in ms:
  c=b[:];ap(c,m);w=-sr(c,-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1)
  if w>v:v=w;bm=m
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,v,-1 if v<=lo else 1 if v>=be else 0,bm)
 return v
def best(b,s,pl,nc):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];d=0;N[0]=0
 while d<40:
  d+=1
  try:
   a=-10**9;cur=None
   for m in ms:
    c=b[:];ap(c,m);w=-sr(c,-s,d-1,-10**9,-a,pl+1,0 if m[1] else nc+1)
    if w>a:a=w;cur=m
   if cur:bm=cur
  except X:break
 return bm
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(q))
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   z=g['position'].split();b=[0]*32
   for i,ch in enumerate(z[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
   s=1 if z[1]=='b' else -1;lg=g['legal_moves']
   if len(lg)==1:mv=lg[0]
   else:
    m=best(b,s,g.get('plies',0),int(z[2]));mv=''.join(nm(i) for i in m[0])
    if mv not in lg:mv=max(lg,key=len) if any(len(x)>4 for x in lg) else lg[0]
   g=post('/move',{'game':g['game'],'move':mv})
if __name__=='__main__':main()

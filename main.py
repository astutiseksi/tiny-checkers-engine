import os,json,urllib.request
RC=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
def nm(i):
 r,c=RC[i];return chr(97+c)+str(r+1)
def ix(s):
 r=int(s[1])-1;c=ord(s[0])-97;return r*4+(c-(r&1))//2
TT={};N=0;BUD=10000
def pst(i):
 r,c=RC[i];return r*9+int(4-abs(c-3.5))*2
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p=='.':continue
  v=300 if p.isupper() else 100
  if p=='b':v+=pst(i)
  elif p=='w':v+=pst(31-i)
  else:
   r,c=RC[i];v+=int(4-abs(c-3.5))*3
  t+=v if p in 'bB' else -v
 return t if s=='b' else -t
def D(p):
 if p=='b':return((1,1),(1,-1))
 if p=='w':return((-1,1),(-1,-1))
 return((1,1),(1,-1),(-1,1),(-1,-1))
def jumps(b,s,i,path,caps,out):
 p=b[i];r,c=RC[i];f=0
 for dr,dc in D(p):
  r1,c1=r+dr,c+dc;r2,c2=r+2*dr,c+2*dc
  if 0<=r2<8 and 0<=c2<8:
   j=r1*4+(c1-(r1&1))//2;k=r2*4+(c2-(r2&1))//2
   q=b[j]
   if b[k]=='.' and q!='.' and (q in 'wW')==(s=='b'):
    f=1;b[j]='.';b[i]='.';b[k]=p
    if(p=='b' and r2==7)or(p=='w' and r2==0):out.append((path+(k,),caps+(j,)))
    else:jumps(b,s,k,path+(k,),caps+(j,),out)
    b[j]=q;b[i]=p;b[k]='.'
 if not f and caps:out.append((path,caps))
def gen(b,s):
 out=[]
 for i,p in enumerate(b):
  if p!='.' and (p in 'bB')==(s=='b'):jumps(b,s,i,(i,),(),out)
 if out:return out
 for i,p in enumerate(b):
  if p!='.' and (p in 'bB')==(s=='b'):
   r,c=RC[i]
   for dr,dc in D(p):
    r1,c1=r+dr,c+dc
    if 0<=r1<8 and 0<=c1<8:
     k=r1*4+(c1-(r1&1))//2
     if b[k]=='.':out.append(((i,k),()))
 return out
def app(b,m):
 n=b[:];p=n[m[0][0]];n[m[0][0]]='.'
 for j in m[1]:n[j]='.'
 e=m[0][-1];r=RC[e][0]
 if p=='b' and r==7:p='B'
 if p=='w' and r==0:p='W'
 n[e]=p;return n
def ms(m):return ''.join(nm(x)for x in m[0])
def vv(b,m):
 v=0
 for j in m[1]:v+=300 if b[j].isupper() else 100
 return v
def srch(b,s,d,al,be,pl,nc):
 global N;N+=1
 if N>BUD:raise StopIteration
 if nc>=40 or pl>=400:return 0
 g=gen(b,s)
 if not g:return-100000+pl
 if d<=0:
  c=[m for m in g if m[1]]
  if not c:return ev(b,s)
  g=c
 k=''.join(b)+s;t=TT.get(k)
 g.sort(key=lambda m:(ms(m)!=t,-vv(b,m)))
 o='w' if s=='b' else 'b';bs=-10**9;bm=None
 for m in g:
  sc=-srch(app(b,m),o,d-1,-be,-al,pl+1,0 if m[1] else nc+1)
  if sc>bs:bs=sc;bm=m
  if bs>al:al=bs
  if al>=be:break
 if bm:TT[k]=ms(bm)
 return bs
def caps(path):
 o=[]
 for a,z in zip(path,path[1:]):
  ra,ca=RC[a];rz,cz=RC[z]
  if abs(ra-rz)==2:
   rm=(ra+rz)//2;cm=(ca+cz)//2;o.append(rm*4+(cm-(rm&1))//2)
 return tuple(o)
def choose(b,s,legal,nc,pl):
 if len(legal)==1:return legal[0]
 global N;N=0;best=legal[0];o='w' if s=='b' else 'b'
 mv=[]
 for m in legal:
  p=tuple(ix(m[i:i+2])for i in range(0,len(m),2));mv.append((p,caps(p)))
 try:
  for d in range(1,25):
   k=''.join(b)+s;t=TT.get(k)
   mv.sort(key=lambda m:(ms(m)!=t,-vv(b,m)))
   cs=-10**9;cb=None
   for m in mv:
    sc=-srch(app(b,m),o,d-1,-10**9,10**9,pl+1,0 if m[1] else nc+1)
    if sc>cs:cs=sc;cb=m
   if cb:best=ms(cb)
   if N>=BUD:break
 except StopIteration:pass
 return best if best in legal else legal[0]
U=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=120)as r:return json.loads(r.read())
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  a=g['position'].split();b=list(a[0]);s=a[1];nc=int(a[2]);lg=g['legal_moves']
  m=choose(b,s,lg,nc,g.get('plies',0))
  if m not in lg:m=max(lg,key=len) if any(len(x)>4 for x in lg) else lg[0]
  g=post('/move',{'game':g['game'],'move':m})

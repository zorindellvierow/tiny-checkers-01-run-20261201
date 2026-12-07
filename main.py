import os,json,sys,urllib.request as r
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def C(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
 return json.load(r.urlopen(q,timeout=9))
N=[[]for _ in range(32)];J=[[]for _ in range(32)]
for q in range(32):
 a=q//4;f=(q%4)*2+(a&1)
 for d in-1,1:
  for e in-1,1:
   b=a+d;c=f+e
   if 0<=b<8 and 0<=c<8:
    t=b*4+(c-(b&1))//2;N[q].append((t,d));b+=d;c+=e
    if 0<=b<8 and 0<=c<8:J[q].append((b*4+(c-(b&1))//2,t))
BD=12000;QN=15000;TT={};HS={};ND=0;QD=0
class X(Exception):pass
def ev(bm,bk,wm,wk,t):
 s=0;mb=mw=n=0;o=bm|bk|wm|wk
 for q in range(32):
  m=1<<q
  if bm&m:s+=100+q//4*6;f=1
  elif bk&m:s+=175;f=1
  elif wm&m:s-=100+42-q//4*6;f=-1
  elif wk&m:s-=175;f=-1
  else:continue
  n+=1;kg=(bk|wk)&m
  for l,d in N[q]:
   if not(o>>l)&1 and(kg or d==f):mb+=f>0;mw+=f<0
 s+=5*(mb-mw)
 if n<10:s=s*(74-n)//50
 return s if t==0 else-s
def gn(bm,bk,wm,wk,t):
 om,ok,em,ek=(wm,wk,bm,bk)if t else(bm,bk,wm,wk)
 out=[]
 def jp(q,a,b,c,d,pa,cp):
  kg=(b>>q)&1;z=[]
  for l,m in J[q]:
   if((c|d)>>m)&1 and not((a|b|c|d)>>l)&1 and m not in cp and(kg or(t==0)==(l>q)):
    x=~(1<<q);a2=a&x;b2=b&x;cr=kg or(l>=28 if t==0 else l<4)
    if cr:b2|=1<<l
    else:a2|=1<<l
    c2,d2=(c&~(1<<m),d)if(c>>m)&1 else(c,d&~(1<<m))
    if cr and not kg:z.append((pa+(l,),cp+(m,)))
    else:
     s=jp(l,a2,b2,c2,d2,pa+(l,),cp+(m,))
     if s:z+=s
     else:z.append((pa+(l,),cp+(m,)))
  return z
 p=om|ok
 while p:
  q=(p&-p).bit_length()-1;p&=p-1;out+=jp(q,om,ok,em,ek,(q,),())
 if out:return out
 o=om|ok|em|ek;f=1 if t==0 else-1;p=om|ok
 while p:
  q=(p&-p).bit_length()-1;p&=p-1
  for l,d in N[q]:
   if not(o>>l)&1 and((ok>>q)&1 or d==f):out.append(((q,l),()))
 return out
def ap(bm,bk,wm,wk,t,m):
 pa,cp=m;q0=pa[0];q1=pa[-1]
 om,ok,em,ek=(wm,wk,bm,bk)if t else(bm,bk,wm,wk)
 om&=~(1<<q0);kg=(ok>>q0)&1;ok&=~(1<<q0)
 if kg or(q1>=28 if t==0 else q1<4):ok|=1<<q1
 else:om|=1<<q1
 for x in cp:
  if(em>>x)&1:em&=~(1<<x)
  else:ek&=~(1<<x)
 if t:return em,ek,om,ok
 return om,ok,em,ek
def qs(bm,bk,wm,wk,t,a,b,pl):
 global QD
 QD+=1
 if QD>QN or pl>16:return ev(bm,bk,wm,wk,t)
 s=ev(bm,bk,wm,wk,t)
 if s>=b:return b
 if s>a:a=s
 for m in gn(bm,bk,wm,wk,t):
  if m[1]:
   v=-qs(*ap(bm,bk,wm,wk,t,m),1-t,-b,-a,pl+1)
   if v>=b:return b
   if v>a:a=v
 return a
def sr(bm,bk,wm,wk,t,d,a,b,pl):
 global ND
 ND+=1
 if ND>BD:raise X
 if d==0:return qs(bm,bk,wm,wk,t,a,b,0)
 ms=gn(bm,bk,wm,wk,t)
 if not ms:return-9999+pl
 k=(bm,bk,wm,wk,t);e=TT.get(k);tm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
  tm=e[3]
 def ok(m):
  v=1000*len(m[1])
  if m==tm:v+=100000
  for x in m[1]:v+=175 if(((wk,bk)[t]>>x)&1)else 100
  return-(v+HS.get((t,m[0][0],m[0][-1]),0))
 ms.sort(key=ok);a0=a;bv=None;bv2=-10**9
 for m in ms:
  v=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-b,-a,pl+1)
  if v>bv2:bv2=v;bv=m
  if v>=b:
   h=(t,m[0][0],m[0][-1]);HS[h]=HS.get(h,0)+d*d;TT[k]=(d,1,b,bv);return b
  if v>a:a=v
 TT[k]=(d,0 if a>a0 else 2,a if a>a0 else bv2,bv)
 return a if a>a0 else bv2
def rt(bm,bk,wm,wk,t):
 global ND,QD
 ND=0;QD=0;ms=gn(bm,bk,wm,wk,t)
 if len(ms)==1:return ms[0]
 b0=ms[0]
 for d in range(1,13):
  try:
   a=-10**9;cb=ms[0];cv=-10**9
   for m in ms:
    v=-sr(*ap(bm,bk,wm,wk,t,m),1-t,d-1,-10**9,-a,0)
    if v>cv:cv=v;cb=m
    if v>a:a=v
   b0=cb
  except X:break
 return b0
def sq(q):return chr(97+(q%4)*2+(q//4&1))+str(q//4+1)
def ps(s):
 p=s.split();b=p[0];t=0 if p[1]=='b' else 1;bm=bk=wm=wk=0
 for i,c in enumerate(b):
  if c=='b':bm|=1<<i
  elif c=='B':bk|=1<<i
  elif c=='w':wm|=1<<i
  elif c=='W':wk|=1<<i
 return bm,bk,wm,wk,t
def main():
 W=D=L=0;g=C('/game',{})
 while g.get('status')!='done':
  n=g['game']
  while g.get('status')=='your_move':
   m=rt(*ps(g['position']));g=C('/move',{'game':n,'move':''.join(sq(q)for q in m[0])})
  o=g.get('outcome');print('game',n,o,file=sys.stderr)
  if o=='win':W+=1
  elif o=='draw':D+=1
  else:L+=1
  g=C('/game',{})
 print('done',W,D,L,file=sys.stderr)
if __name__=='__main__':main()

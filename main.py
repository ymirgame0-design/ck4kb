import json,os,urllib.request as U
V=os.environ["MAKEFUN_ENV_URL"]
N=[0]
LM=int(os.environ.get("MK_LIM","3000"))
D=(1,-1,1,1,-1,-1,-1,1)
A="abcdefgh"
sq=lambda i:A[(i&3)*2+(i>>2&1)]+"12345678"[i>>2]
S=[[-1]*4 for _ in range(32)]
J=[[(-1,-1)]*4 for _ in range(32)]
for i in range(32):
    r=i>>2;f=(i&3)*2+(r&1)
    for k in range(4):
        r1,f1=r+D[2*k],f+D[2*k+1]
        if 0<=r1<8 and 0<=f1<8:
            S[i][k]=r1*4+((f1-(r1&1))>>1)
            r2,f2=r+2*D[2*k],f+2*D[2*k+1]
            if 0<=r2<8 and 0<=f2<8:J[i][k]=(S[i][k],r2*4+((f2-(r2&1))>>1))
def ps(p):
    b=B=w=W=0
    for i in range(32):
        c=p[i]
        if c=="b":b|=1<<i
        elif c=="B":B|=1<<i
        elif c=="w":w|=1<<i
        elif c=="W":W|=1<<i
    return b,B,w,W
def rc(i,g,m,k,e,K,fw,rw,out,q):
    h=0;o=m|k|e|K
    for x in ((0,1,2,3) if g else fw):
        c,p=J[i][x]
        if p<0 or not (e|K)>>c&1 or o>>p&1:continue
        h=1;e1=e&~(1<<c);K1=K&~(1<<c);q2=q+sq(p)
        if not g and p>>2==rw:out.append((m,k|1<<p,e1,K1,q2))
        else:rc(p,g,m,k,e1,K1,fw,rw,out,q2)
    if not h and (not q or len(q)>2):out.append((m|1<<i,k,e,K,q) if not g else (m,k|1<<i,e,K,q))
def gn(m,k,e,K,fw,rw,q=0):
    out=[];b=m
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1;rc(i,0,m^l,k,e,K,fw,rw,out,sq(i))
    b=k
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1;rc(i,1,m,k^l,e,K,fw,rw,out,sq(i))
    if out:return out
    o=m|k|e|K;b=m
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1
        for x in fw:
            j=S[i][x]
            if j>=0 and not o>>j&1:
                t=sq(i)+sq(j)
                out.append((m^l,k|1<<j,e,K,t) if j>>2==rw else (m^l|1<<j,k,e,K,t))
    b=k
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1
        for x in range(4):
            j=S[i][x]
            if j>=0 and not o>>j&1:out.append((m,k^l|1<<j,e,K,sq(i)+sq(j)))
    return out
def mv(b,B,w,W,s,q=0,cn=1):
    m,k,e,K,fw,rw=(b,B,w,W,(0,1),7) if s=="b" else (w,W,b,B,(2,3),0)
    o=gn(m,k,e,K,fw,rw,q)
    if cn==0:return o
    return o if s=="b" else [(d,x,a,c,t) for a,c,d,x,t in o]
AD=(0,0,2,4,7,11,16,0)
MA=[];KG=[]
for i in range(32):
    r=i>>2;f=(i&3)*2+(r&1);v=AD[r]
    if 2<=r<=5 and 2<=f<=5:v+=3
    if f==0 or f==7:v-=1
    if r==0:v+=8 if (f==2 or f==6) else (4 if f==4 else 0)
    MA.append(v);KG.append(3*(min(f,7-f)+min(r,7-r))-6)
def ev(m,k,e,K,s):
    mt=0;po=0;pc=0;b=m|k
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1;pc+=1
        if k>>i&1:mt+=130;po+=KG[i]
        else:mt+=100;po+=MA[i]
    b=e|K
    while b:
        l=b&-b;b^=l;i=l.bit_length()-1;pc+=1;j=31-i
        if K>>i&1:mt-=130;po-=KG[j]
        else:mt-=100;po-=MA[j]
    return mt+po+int(mt*(24-pc)/96)
def ab(b,B,w,W,s,d,a,x):
    N[0]+=1
    ms=mv(b,B,w,W,s,0,1)
    if not ms:return -9999
    m,k,e,K=(b,B,w,W) if s=="b" else (w,W,b,B)
    if d<1 or N[0]>LM:return ev(m,k,e,K,s)
    o="w" if s=="b" else "b";v=-9999
    for c in ms:
        u=-ab(c[0],c[1],c[2],c[3],o,d-1,-x,-(a if a>v else v))
        if u>v:
            v=u
            if v>a:
                a=v
                if a>=x:break
    return v
def pk(b,B,w,W,s,lg):
    o="w" if s=="b" else "b";ms=mv(b,B,w,W,s,1,1)
    if not ms:return lg[0]
    be=lg[0];pv=None
    for dp in range(1,24):
        N[0]=0;v=-9999;bc=None
        for c in (ms if pv is None else [pv]+[c for c in ms if c[4]!=pv[4]]):
            u=-ab(c[0],c[1],c[2],c[3],o,dp-1,-9999,-v)
            if u>v:v=u;bc=c
            if N[0]>LM:break
        if bc is not None and N[0]<=LM:
            be=bc[4];pv=bc
            if abs(v)>9000:break
        else:
            if bc is not None and bc is not ms[0]:be=bc[4]
            break
    return be
def po(p,b):return json.load(U.urlopen(U.Request(V+p,json.dumps(b).encode(),{"content-type":"application/json"})))
while 1:
    g=po("/game",{})
    if g["status"]!="your_move" and not g.get("next_game"):break
    while g["status"]=="your_move":
        s=g["position"][33]
        g=po("/move",{"game":g["game"],"move":pk(*ps(g["position"][:32]),s,g["legal_moves"])})

# Dots along the real streets around Market Street, San Francisco (DataSF), for the air quality scene of the opening. Writes src/streets.json.
import json,math,random
D='raw-data/sf/st.json';LO,LA=-122.4165,37.7755;K=1.42;k=math.cos(math.radians(LA));N=4400
xy=lambda q:((q[0]-LO)*111.32*k/K,(q[1]-LA)*111.32/K);W={'1':1,'2':.85,'3':.62,'4':.38,'5':.2};S=[]
for f in json.load(open(D))['features']:
    c=f['properties'].get('classcode')
    if c in W and f['geometry'] and not f['properties'].get('date_dropped'):
        g=[xy(q) for q in f['geometry']['coordinates']];S+=[(a,b,W[c]) for a,b in zip(g,g[1:])]
inb=lambda x,y:abs(x)<1.22 and abs(y)<1.02
def sample(d):
    P=[];r=0
    for a,b,w in S:
        L=math.dist(a,b);t=r
        while t<L:
            x,y=a[0]+(b[0]-a[0])*t/L,a[1]+(b[1]-a[1])*t/L
            if inb(x,y):P.append((x,y,w))
            t+=d*(.62 if w>=.6 else 1)
        r=t-L
    return P
lo,hi=.005,.2
for _ in range(30):
    m=(lo+hi)/2
    if len(sample(m))>N:lo=m
    else:hi=m
P=sample(hi);random.seed(3);random.shuffle(P);A=''.join(chr(i) for i in range(35,127) if chr(i) not in '\\<');n=len(A);e=lambda v:(lambda q:A[q//n]+A[q%n])(round((v+1.3)/2.6*(n*n-1)))
t=json.dumps(dict(a=A,p=''.join(e(x)+e(y)+A[round(w*(n-1))] for x,y,w in P)),separators=(',',':'));open('src/streets.json','w').write(t);print(len(P),'dots, spacing m',round(hi*K*1000),len(t)//1024,'KB')

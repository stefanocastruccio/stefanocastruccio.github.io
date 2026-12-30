# Packs real data for the wind farm demo into src/saudi.json.
# Global Wind Atlas (mean speed and Weibull shape at 100 m) gives detail; ERA5 at 100 m (Open-Meteo) gives the hour-by-hour changes.
import json,math,numpy as np
from shapely.geometry import shape
W='raw-data/wind/'
v=np.load(W+'wind-speed_100m.npy');k=np.load(W+'combined-Weibull-k_100m.npy');ny,nx=v.shape;b=(34.43375,32.17625,.0997876,.1000472)
s=np.arange(.125,40,.25);p=np.clip((s**3-27)/(12**3-27),0,1);p[(s<3)|(s>25)]=0
def cf(m,q):
    A=m/math.gamma(1+1/q);F=lambda x:1-math.exp(-(x/A)**q);return .85*sum(pp*(F(x+.125)-F(x-.125)) for x,pp in zip(s,p) if pp>0)
C=np.full(v.shape,np.nan)
for j in range(ny):
    for i in range(nx):
        if v[j,i]==v[j,i] and k[j,i]==k[j,i]:C[j,i]=cf(v[j,i],k[j,i])
A=''.join(chr(c) for c in range(35,127) if chr(c) not in '\\<');n=len(A)-1
enc=lambda a,lo,hi:''.join(' ' if x!=x else A[round(min(1,max(0,(x-lo)/(hi-lo)))*n)] for x in a.ravel())
g=shape(json.load(open(W+'sau.json')));polys=[[[round(x,2),round(y,2)] for x,y in q.simplify(.03).exterior.coords] for q in g.geoms if q.area>.02]
era=json.load(open(W+'era/era.json'));pts=[];uv='';days=['2023-01-09','2023-04-10','2023-07-10','2023-10-09'];from datetime import date
off=[(date.fromisoformat(d)-date(2023,1,1)).days*24 for d in days]
cor=[]
for key,(sp,dr) in era.items():
    lo,la=map(float,key.split(','));sp=np.array(sp,float);dr=np.radians(np.array(dr,float));pts.append([lo,la,round(float(np.nanmean(sp)),2)])
    U=-sp*np.sin(dr);V=-sp*np.cos(dr);t=[o+3*h for o in off for h in range(56)];uv+=enc(U[t],-20,20)+enc(V[t],-20,20)
    i,j=int((lo-b[0])/b[2]),int((b[1]-la)/b[3])
    if 0<=i<nx and 0<=j<ny and C[j,i]==C[j,i]:
        x=sp*v[j,i]/np.nanmean(sp);q=np.clip((x**3-27)/(1701),0,1);q[(x<3)|(x>25)]=0;cor.append((C[j,i],.85*q.mean()))
cor=np.array(cor);print('points',len(pts),'atlas share vs hourly share: mean',cor.mean(0),'corr',np.corrcoef(cor.T)[0,1],'cf range',np.nanpercentile(C,[1,50,95,99,100]))
json.dump(dict(b=b,nx=nx,ny=ny,cf=enc(C,0,.6),v=enc(v,2,10),poly=polys,pts=pts,uv=uv,days=days,a=A),open('src/saudi.json','w'),ensure_ascii=False,separators=(',',':'))

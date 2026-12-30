import json,urllib.request,time,sys
from shapely.geometry import shape,Point
W='raw-data/wind/';g=shape(json.load(open(W+'sau.json'))).buffer(.9)
lons=[34+1.25*i for i in range(19)];lats=[15.75+1.25*j for j in range(15)]
P=[(a,b) for b in lats for a in lons if g.contains(Point(a,b))];print(len(P),flush=True);out={}
for i in range(0,len(P),20):
    q=P[i:i+20];u='https://archive-api.open-meteo.com/v1/archive?latitude=%s&longitude=%s&start_date=2023-01-01&end_date=2023-12-31&hourly=wind_speed_100m,wind_direction_100m&wind_speed_unit=ms&models=era5'%(','.join(str(b) for a,b in q),','.join(str(a) for a,b in q))
    for k in range(6):
        try:
            r=json.load(urllib.request.urlopen(u,timeout=170));r=r if isinstance(r,list) else [r];break
        except Exception as e:print('retry',e,getattr(e,'read',lambda:b'')()[:150],flush=True);time.sleep(65)
    for p,d in zip(q,r):out['%g,%g'%p]=[d['hourly']['wind_speed_100m'],d['hourly']['wind_direction_100m']]
    json.dump(out,open(W+'era/era.json','w'));print(len(out),flush=True);time.sleep(55)
print('done')

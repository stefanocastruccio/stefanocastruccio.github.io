# San Francisco outline, neighbourhoods and roads (DataSF), and how exposed each 200 m cell is to traffic. Writes src/sf.json.
import json,math,numpy as np,shapely
from shapely.geometry import shape,box
from shapely.ops import unary_union,linemerge
from shapely import affinity
D='raw-data/sf/';k=math.cos(math.radians(37.76));km=lambda g:affinity.affine_transform(g,[111.32*k,0,0,111.32,-111.32*k*-122.52,-111.32*37.70])
nb=[km(shape(f['geometry'])).buffer(0) for f in json.load(open(D+'n1.json'))['features']]
city=unary_union([n.buffer(.03) for n in nb]).buffer(-.03);main=max(city.geoms,key=lambda g:g.area) if city.geom_type!='Polygon' else city
main=shapely.Polygon(main.exterior).simplify(.035);x0,y0,x1,y1=main.bounds;print('km',x1-x0,y1-y0,main.area)
R={c:[] for c in'123'}
for f in json.load(open(D+'st.json'))['features']:
    c=f['properties'].get('classcode')
    if c in R and f['geometry'] and not f['properties'].get('date_dropped'):
        g=km(shape(f['geometry']))
        if g.intersects(main):R[c].append(g)
S=.2;nx=math.ceil((x1-x0)/S);ny=math.ceil((y1-y0)/S);X,Y=np.meshgrid(x0+(np.arange(nx)+.5)*S,y1-(np.arange(ny)+.5)*S);pts=shapely.points(X.ravel(),Y.ravel())
ins=shapely.contains(main,pts);E=np.zeros(nx*ny)
for c,w,l in(('1',1,.75),('2',.75,.6),('3',.22,.4)):E+=w*np.exp(-shapely.distance(unary_union(R[c]),pts)/l)
E/=np.percentile(E[ins],99);A=''.join(chr(i) for i in range(35,127) if chr(i) not in '\\<')
road=''.join(A[round(min(1,e)*(len(A)-1))] if i else ' ' for e,i in zip(E,ins))
def lines(gs,t,m):
    u=linemerge(unary_union(gs));u=[u] if u.geom_type=='LineString' else u.geoms
    return [[[round(a-x0,2),round(y1-b,2)] for a,b in g.simplify(t).coords] for g in u if g.length>m]
bor=unary_union([n.buffer(.02).boundary for n in nb]) ;seam=linemerge(unary_union([a.buffer(.02).intersection(b.buffer(.02)).boundary for a,b in []])) if 0 else None
nbh=[[[round(a-x0,2),round(y1-b,2)] for a,b in n2.exterior.coords] for n in nb for n2 in [max(n.geoms,key=lambda g:g.area).simplify(.05) if n.geom_type!='Polygon' else n.simplify(.05)] if n2.intersects(main)]
o=dict(w=round(x1-x0,2),h=round(y1-y0,2),s=S,nx=nx,ny=ny,road=road,a=A,city=[[round(a-x0,2),round(y1-b,2)] for a,b in main.exterior.coords],nb=nbh,hi=lines(R['1']+R['2'],.03,.25),lo=lines(R['3'],.04,.4))
t=json.dumps(o,separators=(',',':'));open('src/sf.json','w').write(t);print(nx,ny,ins.sum(),len(t)//1024,'KB',{c:len(v) for c,v in R.items()})

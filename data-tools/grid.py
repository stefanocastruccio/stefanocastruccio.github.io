import rasterio,numpy as np,json
from rasterio.enums import Resampling
W='raw-data/wind/'
for k in('wind-speed_100m','combined-Weibull-k_100m'):
    with rasterio.open(W+'gwa/'+k+'.tif') as r:
        print(k,r.shape,r.bounds,r.nodata,r.overviews(1),r.crs)
        b=r.bounds;nx=round((b.right-b.left)/.1);ny=round((b.top-b.bottom)/.1)
        a=r.read(1,out_shape=(ny,nx),resampling=Resampling.average,masked=True).filled(np.nan);np.save(W+k+'.npy',a);print(a.shape,np.nanpercentile(a,[0,5,50,95,100]))

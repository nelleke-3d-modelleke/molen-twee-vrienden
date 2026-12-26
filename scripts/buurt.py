"""Zet de buurpanden (3DBAG lod 2.2, lokaal/buurt_3dbag.json) om naar lokaal/buurt.npz voor de renders. Draaien met de python van FreeCAD (shapely)."""
import json,os,sys,numpy as np,shapely
from shapely.geometry import Polygon
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/lokaal'); from lok import lok,N,H,HT
B=json.load(open(R+'/lokaal/buurt_3dbag.json')); D=[];K=[];I=[]
for n,o in enumerate(B):
    if any(i in o['id'] for i in('EIGEN',)): print('eigen pand weg'); continue
    v=np.array(o['v']); x,y=lok(v[:,0],v[:,1]); P=np.c_[x,y,v[:,2]-N]
    if '0748100000008800' in o['id']: print('eigen pand weg',o['id']); continue
    b=o['b']; shells=b if isinstance(b[0][0][0],list) else [b]; vals=o['sem']['values']; vals=vals if isinstance(vals[0],list) else [vals]; sf=[q['type'] for q in o['sem']['surfaces']]
    for sh,va in zip(shells,vals):
        for f,si in zip(sh,va):
            t=sf[si] if si is not None else 'WallSurface'
            if t=='GroundSurface': continue
            a=P[f[0]]; nrm=sum(np.cross(a[i]-a[0],a[(i+1)%len(a)]-a[0]) for i in range(len(a))); L=np.linalg.norm(nrm)
            if L<1e-3: continue
            nrm=nrm/L; u=np.cross([0,0,1],nrm) if abs(nrm[2])<.99 else np.array([1.,0,0]); u=u/np.linalg.norm(u); w=np.cross(nrm,u); pr=lambda q:[((p-a[0])@u,(p-a[0])@w) for p in q]
            G=Polygon(pr(a),[pr(P[h]) for h in f[1:]]); G=G if G.is_valid else G.buffer(0)
            for g in getattr(G,'geoms',[G]):
                if g.geom_type!='Polygon' or g.area<.01: continue
                for d in shapely.constrained_delaunay_triangles(g).geoms:
                    c=np.array(shapely.geometry.polygon.orient(d).exterior.coords)[:3]; D.append([a[0]+q[0]*u+q[1]*w for q in c]); K.append(0 if t=='WallSurface' else 2 if nrm[2]>.96 else 1); I.append(n)
# gemene muren die tegen het eigen pand liggen weglaten (die staan al in het model)
EIG=shapely.Point(0,0).buffer(1.).exterior
D=np.array(D,np.float32); K=np.array(K); I=np.array(I); weg=np.array([k==0 and all(EIG.distance(shapely.Point(*p[:2]))<.45 for p in t) for t,k in zip(D,K)]); print('gemene muren weg',weg.sum()); D,K,I=D[~weg],K[~weg],I[~weg]
np.savez_compressed(R+'/lokaal/buurt.npz',t=D,k=np.array(K,np.uint8),i=np.array(I,np.uint16)); print(D.shape,D.reshape(-1,3).min(0),D.reshape(-1,3).max(0))
# bomen: hoogste punten in de laserhoogte boven maaiveld, buiten de panden
from scipy import ndimage
dak=shapely.union_all([shapely.Polygon(t[:,:2]).buffer(.4) for t in D[K!=0]]); g=np.arange(-88,88,.5); X,Y=np.meshgrid(g,g); g0=float(np.nanmedian(HT(X,Y))); m=np.nan_to_num(HT(X,Y),nan=g0); h_=np.nan_to_num(H(X,Y),nan=g0)-m; shapely.prepare(dak); h_[shapely.contains_xy(dak,X,Y)|(np.hypot(X,Y)<9.0)]=0
h_=ndimage.median_filter(h_,5); q=(h_==ndimage.maximum_filter(h_,15))&(h_>3.5); uit=[]
for x,y,z,mm in sorted(zip(X[q],Y[q],h_[q],m[q]-N),key=lambda b:-b[2]):
    if all(np.hypot(x-a[0],y-a[1])>.28*(z+a[2])*.8+1. for a in uit): uit.append((x,y,z,mm))
np.save(R+'/lokaal/bomen.npy',np.array(uit)); print(len(uit),'bomen')

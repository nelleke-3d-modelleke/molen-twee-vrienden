"""Molen De Twee Vrienden (1890), Oude Huijbergsebaan 227, Borgvliet, Bergen op Zoom (rijksmonument 9225) - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = oost, y = noord, z = 0 = erf voor de poort = NAP + 13,1 m.
[L] laserhoogte AHN, [B] BAG-omtrek, [O] luchtfoto, [D] molendatabase, [F] teruggerekend uit foto's (1981-2009), [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='DeTweeVrienden'
for f_ in('gereedschap','bekleding','vrij'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
def A(*p): return np.array(p,float)
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
G1='1 Belt en poort'; G2='2 Romp'; G3='3 Kap'; G4='4 Wieken'; G5='5 Staart en kruiwerk'; G6='6 Erf'
AZP=197.; AZD=107.                               # kompasrichting van de poort met deur, en van de tweede deur [L][F]
AZK=250.; HOEK=42.                               # stand van de kap (naar de wind) [O 2024] en van het wiekenkruis [A]
ZB=4.2; ZR=15.4; RB,RT=3.73,2.68                 # bovenkant belt [L], bovenkant metselwerk, straal van de romp onder [B] en boven [F]
R=lambda z:RB+(z-ZB)*(RT-RB)/(ZR-ZB)
def om(hoek,r=0,z=0): return App.Placement(V(r*1000*math.sin(math.radians(hoek)),r*1000*math.cos(math.radians(hoek)),z*1000),App.Rotation(V(0,0,1),180-hoek)).toMatrix()     # -Y wijst naar buiten
MP,MDR=om(AZP),om(AZD); K0=om(AZK)
# ================================================================ 1. belt: grondlichaam uit de laserhoogte, poort met vleugelmuren
sys.path.insert(0,ROOT+'/scripts/lokaal'); from lok import T as DTM,O as O_,a as a_,h as h_,N as N_
from scipy import ndimage
g=DTM-N_; nan=np.isnan(g); ix=ndimage.distance_transform_edt(nan,return_distances=False,return_indices=True); g=g[tuple(ix)]; g=ndimage.gaussian_filter(np.where(nan,ndimage.gaussian_filter(g,2),g),1.)
def grond(x,y): i=(h_-O_[1]-np.asarray(y))*2-.5; j=(np.asarray(x)+O_[0]-a_)*2-.5; return ndimage.map_coordinates(g,[i,j],order=1,mode='nearest')
WG=1.70; YF=8.15; YV=12.1                        # poort: halve breedte binnen de vleugels, voorvlak, einde van de vleugels (afstand tot het hart) [L][F]
hv=lambda y:np.interp(y,[YF,YF+.35,YV],[ZB+.02,ZB-.25,.55]); uit=lambda y:WG+(np.asarray(y)-YF)*.13                     # hoogte en spreiding van de vleugelmuren
c,s=math.cos(math.radians(180-AZP)),math.sin(math.radians(180-AZP)); wer=lambda x,y:(c*x-s*y,s*x+c*y)
xs=np.unique(np.r_[np.arange(-20,20.01,.5),-WG-.35,WG+.35]); ys=np.unique(np.r_[np.arange(-20,20.01,.5),-YF,-YV]); X,Y=np.meshgrid(xs,ys); wx,wy=wer(X,Y); Z=grond(wx,wy); r_=np.hypot(X,Y)
Z=np.where(r_<4.3,ZB,Z); Z=np.where(r_<7.4,np.maximum(Z,ZB-.06),Z); inn=(abs(X)<uit(-Y)+.36)&(Y<=-YF+.01)&(Y>-YV-.3)
buur=(abs(X)>=uit(-Y)+.34)&(abs(X)<uit(-Y)+2.4)&(Y<=-YF+1)&(Y>-YV-.2); Z=np.where(buur,np.maximum(Z,hv(np.clip(-Y,YF,YV))-.12-.10*(abs(X)-uit(-Y))),Z)      # helling sluit aan op de muren
Z=np.where((abs(X)<uit(-Y)+3)&(Y<-YV+.2),np.minimum(Z,.45),Z); Z=np.where((abs(X)<2.7)&(Y<-YV+.1),np.minimum(Z,-.03),Z); Z=np.where(inn,-.05,Z); Z=np.where((abs(X)<uit(-Y)+.95)&(Y<-YV+.75)&(Y>-YV-1),np.minimum(Z,-.04),Z); Z[[0,-1],:]=-.6; Z[:,[0,-1]]=-.6; P_=np.stack([wx,wy,Z],-1)*1000; top=[]
kl_={'gras':[],'aarde':[]}
for i in range(len(ys)-1):
    for j in range(len(xs)-1):
        q=[P_[i,j],P_[i,j+1],P_[i+1,j+1],P_[i+1,j]]; mx,my=(xs[j]+xs[j+1])/2,(ys[i]+ys[i+1])/2
        if math.hypot(mx,my)<2.9: continue
        if abs(mx)<uit(-my)+.1 and -YV<my<-YF: continue
        if abs(mx)<WG+.3 and -YF<my<-3.: continue                                # boven de gang ligt de gemetselde drempel
        kl_['gras'].append((q[0],q[1],q[2])); kl_['gras'].append((q[0],q[2],q[3]))
mesh('Belt - grondlichaam',np.array(kl_['gras']),G1,'gras')
from scipy.interpolate import RegularGridInterpolator as RGI
from lok import D as DSM
Zi=RGI((ys,xs),Z,bounds_error=False,fill_value=0.); rb=np.random.default_rng(227); loc=lambda wx,wy:(c*wx+s*wy,-s*wx+c*wy)      # kaart -> assen van de poort
rr_=np.linspace(3.6,6.6,9); th_=np.linspace(0,2*math.pi,181); RR_,TH_=np.meshgrid(rr_,th_,indexing='ij'); RR_=RR_+(RR_-3.6)/3*(.10*np.sin(5*TH_)+.07*np.sin(11*TH_+1)); px_,py_=RR_*np.cos(TH_),RR_*np.sin(TH_); pz_=Zi((py_,px_))+.03; pz_[-1]-=.08; Q_=np.stack(wer(px_,py_)+(pz_,),-1)*1000; ok_=~((abs(px_)<WG+.45)&(py_<0)); T_=[]
for i in range(8):
    for j in range(180):
        if ok_[i,j]&ok_[i+1,j]&ok_[i,j+1]&ok_[i+1,j+1]: T_+=[(Q_[i,j],Q_[i+1,j],Q_[i+1,j+1]),(Q_[i,j],Q_[i+1,j+1],Q_[i,j+1])]
mesh('Belt - omlooppad',np.array(T_),G1,'halfverharding')
def vrij_(x,y): r=np.hypot(x,y); return (r>6.9)&(r<17.5)&~((abs(x)<uit(np.clip(-y,YF,40))+.5)&(y<-YF+.9))&~((x>-5.5)&(x<-3.7)&(y<-7.6))
n=26000; x=rb.uniform(-17,17,n); y=rb.uniform(-17,17,n); z=Zi((y,x)); ok=vrij_(x,y)&(z>.12)&(rb.random(n)<np.clip(.30+.45*np.sin(x*.9+1)*np.sin(y*.8)+.12*z,.12,1)); x,y,z=x[ok],y[ok],z[ok]
def halmen(x,y,z,m,h0,h1,b):
    k=np.repeat(np.arange(len(x)),m); N=len(k); a=rb.uniform(0,2*math.pi,N); L=rb.uniform(h0,h1,N); o=np.stack(wer(x[k]+rb.normal(0,.07,N),y[k]+rb.normal(0,.07,N))+(z[k]-.03,),-1)*1000; t=np.stack([np.cos(a),np.sin(a),0*a],-1); q=rb.uniform(.1,.55,N)[:,None]; d=np.stack([-np.sin(a),np.cos(a),0*a],-1)
    return np.stack([o-t*b,o+t*b,o+d*(L[:,None]*q)*1000+np.array([0,0,1000.])*L[:,None]],1)
h_2=len(x)//2; mesh('Begroeiing - gras op de belt',halmen(x[:h_2],y[:h_2],z[:h_2],5,.10,.32,11),G1,'gras'); mesh('Begroeiing - ruigte op de belt',halmen(x[h_2:],y[h_2:],z[h_2:],5,.15,.50,10),G1,'perk')
hv_=ndimage.median_filter(np.nan_to_num(DSM-N_-g),3); wxx,wyy=np.meshgrid((np.arange(DTM.shape[1])+.5)/2+a_-O_[0],h_-O_[1]-(np.arange(DTM.shape[0])+.5)/2); q=(hv_>.55)&(hv_<4.6)&(hv_==ndimage.maximum_filter(hv_,5)); lx,ly=loc(wxx[q],wyy[q]); hh_=np.clip(hv_[q],.6,2.6); ok=vrij_(lx,ly)&(np.hypot(lx,ly)>8.2)&~((abs(lx+1)<4.5)&(ly<-7)); STR=sorted(zip(hh_[ok],lx[ok],ly[ok]),reverse=True); uitg=[]
for hh1,x1,y1 in STR:
    if all(math.hypot(x1-a,y1-b)>.35*(hh1+e) for e,a,b in uitg) and len(uitg)<46: uitg.append((hh1,x1,y1))
def bladeren(C,n,m,rb=rb):                       # losse blaadjes rond bollen (x,y,z,straal) in m
    C=np.array(C); i=rb.choice(len(C),n,p=C[:,3]**2/(C[:,3]**2).sum()); d=rb.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=C[i,:3]+d*C[i,3,None]*rb.uniform(.72,1.05,n)[:,None]; a=rb.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,d+rb.normal(size=(n,3))*.5); b/=np.linalg.norm(b,axis=1)[:,None]; w=(m*rb.uniform(.6,1.3,n))[:,None]; q=[p-a*w,p-b*w*.6,p+a*w,p+b*w*.6]; return np.concatenate([np.stack([q[0],q[1],q[2]],1),np.stack([q[0],q[2],q[3]],1)])*1000
for k in range(3):
    C=[(0,0,.45,.42)]+[(.38*math.cos(t),.38*math.sin(t),rb.uniform(.25,.62),rb.uniform(.22,.33)) for t in np.arange(7)*.9+k]; T_=bladeren(C,1500,.055); L=uitg[k::3]
    if L: nm_='Begroeiing - struik %d (%dx)'%(k+1,len(L)); mesh(nm_,T_,G1,('blad','olijfgroen','blad')[k],[App.Placement(V(*[1000*v for v in wer(x1,y1)],1000*float(Zi((y1,x1)))-120),App.Rotation(V(0,0,1),rb.uniform(0,360))).toMatrix() for hh1,x1,y1 in L]); IN[nm_]=(IN[nm_][0],[V(hh1,hh1,hh1*.95) for hh1,_,_ in L])
print(len(uitg),'struiken')
def pv(P,y0,y1): return pp(P,y0,y1)              # vlak (x,z) in mm als prisma
def baksteen(nm,vl,groep,soort='rood',mats=None):
    """losse bakstenen op vlakken: (oorsprong, u, v, normaal, Polygon mm)"""
    TINT['bak']=[soort+str(i) for i in range(3)]
    for (o,u,v,n),P in vl: bekleed((V(*o),V(*u),V(*v),V(*n)),P,[(k*62.,(k+1)*62.,'bak') for k in range(260)],'x')
    for (gg,kl),l in list(BUF.items()): mesh('%s - %s'%(nm,kl),np.concatenate(l),groep,kl,mats)
    BUF.clear()
W0=1250.; HO=3380.; bo=boogpv=lambda w,ht,zb=0.:Polygon([(p.x,p.z) for p in boog(w,ht,w,zb,rond=True).discretize(80)])
muur=sbox(-WG*1000,0,WG*1000,ZB*1000).difference(bo(W0,HO)); zet('Poort - voormuur',_tr(pv(muur,-YF*1000,-YF*1000+420),MP),G1,'rbakmuur')
bg=bo(W0+230,HO+230).difference(bo(W0,HO)).intersection(sbox(-9e3,HO-W0,9e3,9e3)); baksteen('Poort - voormuur',[(((0,-YF*1000,0),(1,0,0),(0,0,1),(0,-1,0)),muur.difference(bg.buffer(2)).intersection(sbox(-9e3,0,9e3,ZB*1000-420)))],G1,mats=[MP])

def bogensteen(r0,n_):
    l=[]
    for i in range(n_): a=(i+.06)*math.pi/n_; b=(i+.94)*math.pi/n_; l.append(Polygon([(rr*math.cos(t),HO-W0+rr*math.sin(t)) for rr,t in((r0,a),(r0+106,a),(r0+106,b),(r0,b))]))
    return l
reeks('Poort - rollagen van de boog',comp([pv(x,-YF*1000-12,-YF*1000+20) for x in bogensteen(W0+4,46)+bogensteen(W0+118,52)]),[MP],G1,'rood1')
zet('Poort - gewelf',_tr(pv(bo(W0+200,HO+200,-10).difference(bo(W0,HO,-20)),-YF*1000+420,-3300),MP),G1,'rbakmuur'); zet('Poort - vloer',_tr(box(-W0-150,W0+150,-YF*1000-300,-3300,-60,8),MP),G1,'klinker')
dv=bo(W0-6,HO-6); zet('Bergdeuren (merbau)',_tr(pv(dv,-YF*1000+1750,-YF*1000+1810),MP),G1,'deurbruin')
zet('Bergdeuren - naden en klampen',_tr(comp([pv(sbox(x-5,0,x+5,9e3).intersection(dv),-YF*1000+1746,-YF*1000+1752) for x in np.arange(-1190,1200,140)]+[pv(sbox(-9e3,z,9e3,z+130).intersection(dv.buffer(-60)).difference(sbox(-30,0,30,9e3)),-YF*1000+1725,-YF*1000+1750) for z in(420,1700)]),MP),G1,'hout')
zet('Poort - groene balk',_tr(box(-1420,1420,-YF*1000-95,-YF*1000+60,ZB*1000-400,ZB*1000-140),MP),G1,'molengroen'); zet('Poort - dekrand',_tr(comp([box(-WG*1000-10,WG*1000+10,-YF*1000-70,-YF*1000+330,ZB*1000-140,ZB*1000+20)]),MP),G1,'zandsteen')
zet('Poort - terras boven de gang',_tr(box(-WG*1000-320,WG*1000+320,-YF*1000+300,-3000,ZB*1000-260,ZB*1000+4),MP),G1,'klinker')
zet('Poort - sluitsteen',_tr(comp([box(-330,330,-YF*1000-22,-YF*1000+20,HO+255,HO+400)]),MP),G1,'hardsteen')
vl=[]                                            # vleugelmuren: lopen naar buiten uit en zakken met de belt mee [F]
for e in(-1,1):
    yy=np.linspace(YF,YV,9); bi=[(e*uit(y)*1000,-y*1000,hv(y)*1000) for y in yy]; bu=[(e*(uit(y)+.35)*1000,-y*1000,hv(y)*1000) for y in yy]; S_=[]
    for a,b,a2,b2 in zip(bi,bi[1:],bu,bu[1:]):
        n0=lambda p:(p[0],p[1],-150.); S_.append(veelvlak([[n0(a),n0(b),b,a],[n0(a2),n0(b2),b2,a2],[a,b,b2],[a,b2,a2],[n0(a),n0(b),n0(b2),n0(a2)],[n0(a),a,a2,n0(a2)],[n0(b),b,b2,n0(b2)]]))
    zet('Vleugelmuur %s'%('links' if e<0 else 'rechts'),_tr(comp(S_),MP),G1,'rbakmuur')
    a,b=A(*bi[0]),A(*bi[-1]); d=b-a; d[2]=0; L=np.linalg.norm(d); d/=L; n=np.cross(d,(0,0,1))*(1 if e<0 else -1); n=n if n[0]*e<0 else -n; u=d if np.cross(d,(0,0,1))@n>0 else -d; o=a.copy() if u is d else b.copy(); o[2]=0
    pr=[(((A(*p)-o)@u),p[2]) for p in bi]; pol=Polygon([(pr[0][0],0)]+pr+[(pr[-1][0],0)]).buffer(0); vl.append(((o,u,(0,0,1),n),pol))
    fa,fb=A(*bi[-1]),A(*bu[-1]); u=(1,0,0); vl.append((((min(fa[0],fb[0]),fa[1],0),u,(0,0,1),(0,-1,0)),sbox(0,0,350,hv(YV)*1000)))
    # deklaag van stenen op hun kant
    m=62; D_=[]
    for i in range(m):
        y0,y1=YF+(YV-YF)*(i+.05)/m,YF+(YV-YF)*(i+.95)/m; p=[(e*(uit(y0)-.02)*1000,-y0*1000,hv(y0)*1000),(e*(uit(y0)+.37)*1000,-y0*1000,hv(y0)*1000),(e*(uit(y1)+.37)*1000,-y1*1000,hv(y1)*1000),(e*(uit(y1)-.02)*1000,-y1*1000,hv(y1)*1000)]; t=[(a_1,b_1,c_1+62) for a_1,b_1,c_1 in p]
        D_+=[(t[0],t[1],t[2]),(t[0],t[2],t[3])]+sum([[(p[k],p[(k+1)%4],t[(k+1)%4]),(p[k],t[(k+1)%4],t[k])] for k in range(4)],[])
    mesh('Vleugelmuur - rollaag %s'%('links' if e<0 else 'rechts'),zetm(np.array(D_),nm4(MP)),G1,'rood2')
baksteen('Vleugelmuren',vl,G1,mats=[MP])
hk=[]                                            # wit hek boven de poort (2003) [F 2009]
for x in(-2050,-680,680,2050): hk.append(box(x-40,x+40,-YF*1000-60,-YF*1000+20,ZB*1000-(520 if abs(x)>2e3 else 20),ZB*1000+1050))
hk+=[box(-2150,2150,-YF*1000-85,-YF*1000-55,z,z+110) for z in(ZB*1000+560,)]+[box(-2150,2150,-YF*1000-80,-YF*1000+40,ZB*1000+1040,ZB*1000+1090)]; zet('Hek boven de poort',_tr(comp(hk),MP),G1,'wit')
tr=[]                                            # houten trap links op de belt [F 2009]
for i in range(20): y=-14.6+i*.32; x,y2=wer(-4.7+.02*i,y); z=float(grond([x],[y2])[0]); tr.append(box((-4.7+.02*i-.55)*1000,(-4.7+.02*i+.55)*1000,y*1000,(y+.30)*1000,z*1000-450,z*1000+110))
zet('Trap op de belt',_tr(comp(tr),MP),G1,'bakhout'); po=[]
for i in range(14):
    h=AZK+180+i*360/14
    if abs((h-AZP+180)%360-180)>17: po.append(om(h,7.25,ZB-.35))
reeks('Kruipalen',comp([box(-95,95,-95,95,0,620),box(-75,75,-75,75,620,650)]),po,G1,'bakhout'); log('belt')
# ================================================================ 2. romp: taps metselwerk [B][F]
rg2=np.random.default_rng(1890); OPN=[]                                           # openingen (azimut, z onder, halve breedte, hoogte, boog)
def opening(hoek,z,w,h): OPN.append((hoek,z,w,h))
opening(AZP,ZB,.50,2.25); opening(AZD,ZB,.50,2.25); opening(AZP,8.75,.28,1.30); opening(AZD,8.75,.28,1.30)
ops=[(hh,z,w,bpv(w*1000,(z+h)*1000,w*1000,z*1000,rond=True)) for hh,z,w,h in OPN]; RO_=(AZD,12.85,.30)
rmp=Part.makeCone((RB-.008)*1000,(RT-.008)*1000,(ZR-ZB)*1000,V(0,0,ZB*1000)).cut(Part.makeCone((RB-.65)*1000,(RT-.55)*1000,(ZR-ZB)*1000+20,V(0,0,ZB*1000-10)))
gt=[_tr(pp(P,-5200,-1500),om(hh)) for hh,z,w,P in ops]+[_tr(Part.makeCylinder(300,3500,V(0,-5000,RO_[1]*1000),V(0,1,0)),MDR)]; rmp=rmp.cut(gt); zet('Romp - kern',rmp,G2,'bakvoeg'); zet('Romp - donkere binnenkant',Part.makeCone((RB-.8)*1000,(RT-.7)*1000,(ZR-ZB)*1000-100,V(0,0,ZB*1000)),G2,'nacht')
def ring(P,b): return P.buffer(b,cap_style=2,join_style=1).difference(P)
WIT=[]; VRIJ=[]                                  # witte bogen en de plekken zonder baksteen, als (azimut, vlak in x,z)
for hh,z,w,P in ops:
    zs=max(p[1] for p in P.exterior.coords)-w*1000; b_=ring(P,265 if w>.4 else 185).intersection(sbox(-3e3,zs-(150 if w>.4 else 60),3e3,3e4)); WIT.append((hh,b_)); VRIJ.append((hh,shapely.union_all([P,b_])))
C_=shapely.Point(0,RO_[1]*1000).buffer(300); WIT.append((AZD,C_.buffer(110).difference(C_))); VRIJ.append((AZD,C_.buffer(110)))
VLK2=[(AZP,x,13.85,.46,.40) for x in(-.68,.66)]+[(AZD,x,7.30,.58,.50) for x in(-.55,.5)]           # oranje herstelde plekken [F]
def kegel(hh,P,d0,d1,st=90.):
    """vlak P (x,z) rechtdoor geprojecteerd op de kegel; dikte van d0 tot d1 (mm) buiten het metselwerk"""
    T_=[]; f=shapely.segmentize(P,st)
    for gg in getattr(f,'geoms',[f]):
        if gg.geom_type!='Polygon' or gg.area<50: continue
        ro=lambda q,d:np.stack([q[:,0],-np.sqrt(np.maximum((R(q[:,1]/1000)*1000+d)**2-q[:,0]**2,1)),q[:,1]],-1)
        for t in shapely.constrained_delaunay_triangles(shapely.segmentize(gg,st)).geoms: co=np.array(shapely.geometry.polygon.orient(t).exterior.coords)[:3]; T_.append(ro(co,d1))
        for ri in[gg.exterior]+list(gg.interiors):
            co=np.array(ri.coords); a,b=ro(co,d0),ro(co,d1)
            for i in range(len(co)-1): T_+=[np.array([a[i],a[i+1],b[i+1]]),np.array([a[i],b[i+1],b[i]])]
    return zetm(np.array(T_),nm4(om(hh)))
def spaken(cx,cz,r0,r1,a0,a1,n): return [Polygon([(cx+rr*math.cos(t),cz+rr*math.sin(t)) for rr,t in((r0,a),(r1,a),(r1,b),(r0,b))]) for a,b in[(a0+(a1-a0)*(i+.05)/n,a0+(a1-a0)*(i+.95)/n) for i in range(n)]]
for i,(hh,b_) in enumerate(WIT):
    if i<len(ops): _,z,w,P=ops[i]; zc=max(p[1] for p in P.exterior.coords)-w*1000; L=spaken(0,zc,w*1000,w*1000+(265 if w>.4 else 185),-.25,math.pi+.25,round((w*1000+130)*math.pi/64))
    else: L=spaken(0,RO_[1]*1000,300,410,0,2*math.pi,34)
    mesh('Witte boog %d - voeg'%(i+1),kegel(hh,b_,-30,3),G2,'mwit'); mesh('Witte boog %d'%(i+1),np.concatenate([kegel(hh,x.intersection(b_),-10,rg2.uniform(11,20)) for x in L if x.intersection(b_).area>500]),G2,'gwit')
def cirkeldeel(t): return (t+math.pi)%(2*math.pi)-math.pi
LH=66.; rij=[]; B_=[]; rg2=np.random.default_rng(1890); n_l=int((ZR-ZB)*1000/LH)
gaten=[(AZK*0+i*30.,ZR-.42) for i in range(12)]  # steigergaten onder de kap [F]
for l in range(n_l):                             # elke laag eigen aantal stenen, halfsteens verspringend
    z0,z1=ZB*1000+l*LH+5.5,ZB*1000+(l+1)*LH-5.5; r0,r1=R(z0/1000)*1000,R(z1/1000)*1000; n=int(2*math.pi*r0/218); t0=(l%2)*math.pi/n+rg2.uniform(0,.004); t=t0+np.arange(n)*2*math.pi/n; h=5.5/r0; a,b=t+h,t+2*math.pi/n-h; B_.append(np.c_[a,b,np.full(n,z0),np.full(n,z1),np.full(n,r0),np.full(n,r1)])
B_=np.concatenate(B_); az=np.degrees((B_[:,0]+B_[:,1])/2); weg=np.zeros(len(B_),bool); deel=[]
for hh,P in VRIJ:                                # hoek t is met de klok mee vanaf noord
    t=np.radians(hh); d0,d1=cirkeldeel(B_[:,0]-t),cirkeldeel(B_[:,1]-t); x0,x1=-np.sin(d0)*B_[:,4],-np.sin(d1)*B_[:,4]; ok=(abs(d0)<1.)&(abs(d1)<1.); bx=shapely.box(np.minimum(x0,x1),B_[:,2],np.maximum(x0,x1),B_[:,3]); Q=P.buffer(8); raak=ok&shapely.intersects(Q,bx); weg|=raak
    for i in np.flatnonzero(raak):
        r=bx[i].difference(Q)
        if r.area>1500: deel.append((hh,r))
for hh,z in gaten: weg|=(abs(cirkeldeel(np.radians(az)-math.radians(hh)))<.026)&(B_[:,3]>z*1000-60)&(B_[:,2]<z*1000+60)
nieuw=np.zeros(len(B_),bool)
for hh,x,z,bb,hg in VLK2: xx=-np.sin(cirkeldeel(np.radians(az)-math.radians(hh)))*B_[:,4]; nieuw|=(abs(cirkeldeel(np.radians(az)-math.radians(hh)))<1)&(abs(xx-x*1000)<bb*500)&(abs((B_[:,2]+B_[:,3])/2-z*1000)<hg*500)
los=rg2.random(len(B_))<.012                     # losse oranje stenen
U=8.; pt=lambda t,r,z:np.stack([r*np.sin(t),r*np.cos(t),z],-1); D=B_
def stenen(D,U=None):
    a,b,z0,z1,r0,r1=D.T; U=rg2.triangular(3,9,19,len(D)) if U is None else U; v=[pt(b,r0+U,z0),pt(a,r0+U,z0),pt(a,r1+U,z1),pt(b,r1+U,z1)]; w=[pt(b,r0-4,z0),pt(a,r0-4,z0),pt(a,r1-4,z1),pt(b,r1-4,z1)]; T_=[np.stack([v[0],v[1],v[2]],1),np.stack([v[0],v[2],v[3]],1)]
    for i in range(4): j=(i+1)%4; T_+=[np.stack([w[i],w[j],v[j]],1),np.stack([w[i],v[j],v[i]],1)]
    return np.concatenate(T_)
am=np.radians(az); zm=(D[:,2]+D[:,3])/2000; vlk_=sum(q*np.sin(f*am+g_*zm+h) for q,f,g_,h in((1.,3,.55,.4),(.8,5,-.9,2.),(.7,8,1.7,4.),(.6,13,-2.3,1.),(.45,21,3.9,5.)))      # grote vlekken in het metselwerk
vlk_+=1.1*np.exp(-(zm-ZB)/.7)+.8*np.exp(-(ZR-zm)/.9); w_=vlk_+rg2.normal(0,1.15,len(D)); ti=np.select([w_>2.9,w_>1.1,w_>-.6,w_>-2.5],[3,1,0,2],4)
for k in range(5): mesh('Romp - baksteen %d'%(k+1),np.concatenate([stenen(D[~weg&~nieuw&~los&(ti==k)])]+([kegel(hh,r,-4,U) for hh,r in deel] if k==1 else [])),G2,'kerk%d'%k)
mesh('Romp - herstelde plekken',stenen(D[~weg&(nieuw|los)]),G2,'rood2')
for hh,z in gaten: pass
reeks('Steigergaten',box(-55,55,-R(ZR-.42)*1000-2,-R(ZR-.42)*1000+160,(ZR-.42)*1000-62,(ZR-.42)*1000+62),[om(h) for h,_ in gaten],G2,'nacht'); log('metselwerk')
# band rood-wit-blauw onder de kap [F 2009]
rr=RT*1000; zet('Romp - band rood',draai([(rr-200,15640),(rr+70,15640),(rr+70,15740),(rr-200,15740)]).cut(Part.makeCylinder(rr-150,900,V(0,0,15200))),G2,'vlagrood'); zet('Romp - band wit',draai([(rr-200,15540),(rr+55,15540),(rr+55,15640),(rr-200,15640)]).cut(Part.makeCylinder(rr-150,900,V(0,0,15200))),G2,'wit'); zet('Romp - band blauw',draai([(rr-200,15390),(rr+45,15390),(rr+45,15540),(rr-200,15540)]).cut(Part.makeCylinder(rr-150,900,V(0,0,15200))),G2,'vlagblauw')
def leunen(hh,z): return om(hh)*App.Matrix(1,0,0,0, 0,1,0,-R(z)*1000, 0,0,1,z*1000, 0,0,0,1)*App.Rotation(V(1,0,0),-math.degrees(math.atan((RB-RT)/(ZR-ZB)))).toMatrix() if False else om(hh)*schuif(0,-R(z)*1000,z*1000)
# deuren: kozijn, blad open tegen de muur (poortkant) en dicht [F]
def deurvorm(w,h,d,rand): P=bpv(w,h,w,0,rond=True); return P
P=bpv(500,2250,500,0,rond=True); kz=pp(P.difference(P.buffer(-55)).intersection(sbox(-9e3,0,9e3,9e3)),170,260); reeks('Deurkozijn',kz,[leunen(AZP,ZB),leunen(AZD,ZB)],G2,'wit')
bl=P.buffer(-6); zet('Deur - dicht blad',_tr(pp(bl.buffer(-45),185,235),leunen(AZD,ZB)),G2,'deurgrijs'); nd=[pp(sbox(x-4,60,x+4,2300).intersection(bl.buffer(-50)),180,187) for x in np.arange(-375,400,125)]; zet('Deur - naden',_tr(comp(nd),leunen(AZD,ZB)),G2,'zinkdonker'); zet('Deur - gehengen',_tr(comp([box(-430,120,172,186,z,z+45) for z in(450,1500)]+[box(330,360,150,186,1010,1130)]),leunen(AZD,ZB)),G2,'zwart')
q=[pp(bl,0,45)]+[pp(sbox(-460,z,460,z+110),45,70) for z in(380,1420)]; ob=comp(q); t=math.radians(-14.5); MO=om(AZP-15.6)*App.Placement(V(0,-R(ZB)*1000-105,ZB*1000+25),App.Rotation(V(1,0,0),-5.3)).toMatrix(); zet('Deur - open blad tegen de muur',_tr(ob,MO),G2,'deurgrijs'); zet('Deur - naden open blad',_tr(comp([pp(sbox(x-4,30,x+4,2300).intersection(bl.buffer(-20)),-4,3) for x in np.arange(-375,400,125)]),MO),G2,'zinkdonker')
zet('Halfhoog hekje in de deur',_tr(comp([box(x-32,x+32,100,125,60,1000) for x in np.arange(-380,381,108)]+[box(-430,430,125,150,z,z+80) for z in(180,780)]),leunen(AZP,ZB)),G2,'beschot')
P=bpv(280,1300,280,0,rond=True); rk=[pp(P.difference(P.buffer(-45)),230,290)]+[box(-14,14,240,280,0,1290)]+[box(-270,270,240,280,z-13,z+13) for z in(340,680,1020)]; rk=comp(rk); reeks('Vensterraam',rk,[leunen(AZP,8.75),leunen(AZD,8.75)],G2,'molengroen'); reeks('Vensterglas',pp(P,262,268),[leunen(AZP,8.75),leunen(AZD,8.75)],G2,'glas'); reeks('Vensterdorpel',box(-330,330,-60,240,-70,0),[leunen(AZP,8.75),leunen(AZD,8.75)],G2,'hardsteen')
c0=shapely.Point(0,0).buffer(300); rn=[pp(c0.difference(c0.buffer(-45)),180,240),box(-13,13,190,230,-290,290),box(-290,290,190,230,-13,13)]; zet('Rond venster - raam',_tr(comp(rn),leunen(AZD,RO_[1])),G2,'wit'); zet('Rond venster - glas',_tr(pp(c0,206,212),leunen(AZD,RO_[1])),G2,'glas')
reeks('Deurdorpel',box(-560,560,-90,300,-60,18),[leunen(AZP,ZB),leunen(AZD,ZB)],G2,'hardsteen'); log('romp')
# ================================================================ 3. kap, lokaal: voorkant = -Y, rechts gezien van voren = +X
ZK=15.78                                         # onderkant kap
ST=[(-2.78,1.62,2.62),(-2.35,2.18,2.88),(-1.7,2.62,3.05),(-1.,2.88,3.12),(-.2,2.98,3.12),(.6,2.95,3.02),(1.3,2.80,2.78),(2.0,2.52,2.32),(2.6,2.15,1.78),(3.05,1.78,1.32)]        # y, halve breedte, hoogte [F][L]
th=np.linspace(0,math.pi,33)
def snede(y,b,h,e=0.): cx,sn=np.cos(th),np.sin(th); w=np.interp(y,[-2.78,-1.,1.,3.05],[1.62,1.32,1.22,1.12]); return np.stack([(b+e)*np.sign(cx)*abs(cx)**.93*1000,np.full(33,y*1000),(ZK+(h+e)*abs(sn)**w)*1000],-1)      # vooraan spitser
yy=np.linspace(ST[0][0],ST[-1][0],27); S0=np.array(ST); bk=np.interp(yy,S0[:,0],S0[:,1]); hk_=np.interp(yy,S0[:,0],S0[:,2]); bk=ndimage.gaussian_filter1d(bk,1.2,mode='nearest'); hk_=ndimage.gaussian_filter1d(hk_,1.,mode='nearest')
def huidk(e,rk=0): 
    G=np.array([snede(y,b,h,e) for y,b,h in zip(yy,bk,hk_)]); T_=[]
    for i in range(len(G)-1):
        for j in range(32): T_+=[(G[i,j],G[i+1,j],G[i+1,j+1]),(G[i,j],G[i+1,j+1],G[i,j+1])]
    return np.array(T_),G
T1,G_=huidk(0); T2,GI=huidk(-.07); nr=[]
for G__,H_ in((G_[0],GI[0]),(G_[-1],GI[-1])):
    for j in range(32): nr+=[(G__[j],G__[j+1],H_[j+1]),(G__[j],H_[j+1],H_[j])]
for i in range(len(G_)-1):
    for j in(0,32): nr+=[(G_[i,j],G_[i+1,j],GI[i+1,j]),(G_[i,j],GI[i+1,j],GI[i,j])]
n_=np.cross(T1[:,1]-T1[:,0],T1[:,2]-T1[:,0]); m_=T1.mean(1)-A(0,0,16500); vl_=np.einsum('ij,ij->i',n_,m_)<0; T1[vl_]=T1[vl_][:,::-1]; mesh('Kap - dakleer',np.concatenate([T1,T2,np.array(nr)]),G3,'dakleer',[K0])
ba=[]                                            # naden van de banen dakleer: schuin over de kap [F 1981]
for i in range(1,len(yy)-1,2): ba.append(veeg(snede(yy[i],bk[i],hk_[i],.004),PLAT(26,7),vn=(0,1,0)))
mesh('Kap - naden van het dakleer',np.concatenate(ba),G3,'zwart',[K0]); sp_=[]
for i in range(1,len(yy)-1,2):
    q_=snede(yy[i],bk[i],hk_[i],.007)
    for a,b in zip(q_,q_[1:]):
        for t in(.25,.75): sp_.append(zetm(lat((9,0),(6,5),(0,7),n=6),naar(a+(b-a)*t+A(0,14,0),(a+b)/2-A(0,yy[i]*1000,16900))))
mesh('Kap - spijkers in het dakleer',np.concatenate(sp_),G3,'staaldonker',[K0])
q_=G_[:,16]; mesh('Kap - nokstrook',veeg(q_+A(0,0,14),PLAT(16,300),vn=None),G3,'zwart',[K0])
rd=[]                                            # rand onderaan met spantvoeten
for e in(0,32): rd.append(veeg(G_[:,e]+A(0,0,-40),PLAT(60,130),vn=None))
mesh('Kap - boeiplank',np.concatenate(rd),G3,'molengroen',[K0])
on=[(G_[i,0]*A(.97,1,1),G_[i+1,0]*A(.97,1,1),G_[i+1,32]*A(.97,1,1),G_[i,32]*A(.97,1,1)) for i in range(len(G_)-1)]; mesh('Kap - onderkant',np.array([t for a,b,c1,d in on for t in((a,b,c1),(a,c1,d))])+A(0,0,-30),G3,'bakhout',[K0])
reeks('Kap - klossen van de kruivloer',box(-45,45,-RT*1000-190,-RT*1000+300,ZK*1000-130,ZK*1000-20),[om(i*10.) for i in range(36)],G3,'wit')
# voorkant: geschilderd beschot met stormluiken rond de as, windpeluw, baard
f0=Polygon([(p[0],p[2]) for p in G_[0]]).buffer(-20); Y0=-2780.; AX=(0,Y0-1000,17150.); TILT=math.radians(9.)   # hart wiekenkruis
zet('Voorkant - beschot',_tr(pp(f0,Y0+30,Y0+70),K0),G3,'molengroen'); zet('Voorkant - naden',_tr(comp([pp(sbox(-9e3,z,9e3,z+9).intersection(f0),Y0+26,Y0+32) for z in np.arange(ZK*1000+500,18400,170)]),K0),G3,'zwart')
kr=[pp(f0.difference(f0.buffer(-130)).intersection(sbox(-9e3,16250,9e3,3e4)),Y0-35,Y0+75)]; zet('Voorkant - windveren',_tr(comp(kr),K0),G3,'wit')
fi=f0.buffer(-135); zet('Voorkant - openingen naast de as',_tr(comp([pp(sbox(e*350 if e>0 else -620,16430,620 if e>0 else e*350,17900).intersection(fi),Y0+4,Y0+29) for e in(-1,1)]),K0),G3,'zwart')
zet('Voorkant - stijlen',_tr(comp([pp(sbox(x-45,16380,x+45,17950).intersection(fi),Y0-40,Y0+30) for x in(-660,-350,350,660)]+[pp(sbox(-705,16290,705,16400).intersection(fi),Y0-45,Y0+30)]),K0),G3,'molengroen')
sch=[Polygon([(-335,z+6),(335,z+6),(335,z+226),(-335,z+226)]).intersection(fi) for z in np.arange(16060,17900,232)]      # middenschot van liggende planken, met een gegolfde onderrand (foto 1981)
sch[0]=sch[0].difference(shapely.union_all([shapely.Point(x,16058).buffer(62) for x in(-250,-85,85,250)])); zet('Voorkant - middenschot',_tr(comp([pp(q,Y0-72-6*(k%2),Y0-30) for k,q in enumerate(sch) if q.area>1000]),K0),G3,'molengroen')
wp=bk[0]*1000+140; zet('Windpeluw',_tr(comp([box(-wp,wp,Y0-190,Y0+120,ZK*1000+130,ZK*1000+470)]),K0),G3,'molenblauw'); zet('Windpeluw - lijsten',_tr(comp([box(-wp,wp,Y0-200,Y0-185,ZK*1000+z,ZK*1000+z+34) for z in(135,432)]),K0),G3,'wit')
reeks('Windpeluw - kraagstukken',profiel([(Y0-170,ZK*1000+130),(Y0+60,ZK*1000+130),(Y0+60,ZK*1000-190),(Y0-40,ZK*1000-160),(Y0-150,ZK*1000-20)],-85,85),[K0*schuif(x,0,0) for x in(-1250,0,1250)],G3,'wit')
# baard met geschulpte rand en tekst [F 1981]
wb=1720.; zo=ZK*1000-20; gl=[(-wb,zo-330),(-wb+60,zo-400)]; bogen=[(-wb+60,-1180,120),(-1180,-640,190),(-640,-250,240),(-250,250,290),(250,640,240),(640,1180,190),(1180,wb-60,120)]; pn=[(-wb,zo)]+[(-wb,zo-330)]
for a,b,d in bogen: pn+=[(a+(b-a)*k/12,zo-360-d*.55-d*.45*math.sin(math.pi*k/12)*1.6) for k in range(13)]
pn+=[(wb,zo-330),(wb,zo)]; BA=Polygon(pn).buffer(0); YB=Y0-150
zet('Baard',_tr(pp(BA,YB,YB+34),K0),G3,'molenblauw'); zet('Baard - witte rand',_tr(pp(BA.difference(BA.buffer(-34)).intersection(sbox(-9e3,0,9e3,zo-300)),YB-10,YB+40),K0),G3,'wit')
FP=FontProperties(family='DejaVu Serif',weight='bold')
def tekst(t,h,x,z,yv=YB):                        # letters als losse vormen
    p=TextPath((0,0),t,size=100,prop=FP); P=[Polygon(q) for q in p.to_polygons() if len(q)>3]; P=sorted(P,key=lambda q:-q.area); u=Polygon()
    for q in P: q=q.buffer(0); u=u.difference(q) if u.contains(q.representative_point()) else u.union(q)
    k=h/73.; b=u.bounds; u=shapely.affinity.affine_transform(u,[k,0,0,k,x-(b[0]+b[2])/2*k,z]); return pp(u,yv-9,yv+6)
tx=[tekst('DE TWEE',118,-700,zo-265),tekst('VRIENDEN',118,700,zo-265),tekst('J.C.W',112,-830,zo-445),tekst('F.C.v.D',112,830,zo-445),tekst('1890',118,0,zo-545)]
zet('Baard - tekst',_tr(comp(tx),K0),G3,'wit')
lk=[]                                            # luikjes opzij in de kap [F]
for e in(-1,1):
    o=A(e*2700,-1250,ZK*1000+1130); n=A(e*1.,-.12,.42); lk.append((o,n,e))
lk2=[mt(nm4(K0)@naar(o,n,(0,1,0))) for o,n,e in lk]; reeks('Kapluik - kozijn',box(-270,270,-330,330,-160,45).cut(box(-215,215,-275,275,-200,80)),lk2,G3,'zwart'); reeks('Kapluik',box(-215,215,-275,275,-60,14),lk2,G3,'groen')
# achterkant: open galerij met witte balk, stijlen, schuin schild [F]
ya=yy[-1]*1000; f1=Polygon([(p[0],p[2]) for p in G_[-1]]).buffer(-15); zet('Achterkant - balk',_tr(comp([box(-bk[-1]*1000-60,bk[-1]*1000+60,ya-60,ya+110,ZK*1000-60,ZK*1000+330)]),K0),G3,'wit'); reeks('Achterkant - kraagstukken',profiel([(-ya-130,ZK*1000-60),(-ya+200,ZK*1000-60),(-ya+200,ZK*1000-300),(-ya-60,ZK*1000-230)],-90,90),[K0*App.Placement(V(),App.Rotation(V(0,0,1),180)).toMatrix()*schuif(x,0,0) for x in(-1350,1350)],G3,'wit')
op1=f1.intersection(sbox(-9e3,ZK*1000+330,9e3,9e4)); zet('Achterkant - donkere opening',_tr(pp(op1,ya-90,ya-60),K0),G3,'nacht'); zet('Achterkant - stijlen en regel',_tr(comp([pp(f1.difference(f1.buffer(-110)).intersection(sbox(-9e3,ZK*1000+330,9e3,9e4)),ya-50,ya+50)]+[pp(sbox(x-60,ZK*1000+330,x+60,9e4).intersection(f1),ya-40,ya+40) for x in(-900,-330,330,900)]),K0),G3,'molengroen'); log('kap')
# ================================================================ 4. wieken: Oud-Hollands, vlucht 25,50 m [D]
AS=K0*App.Placement(V(*AX),App.Rotation(V(1,0,0),-math.degrees(TILT))).toMatrix()        # lokaal: -Y = asrichting naar voren (omhoog), vlak XZ = wiekenkruis
zet('Molenas',_tr(comp([Part.makeCylinder(240,1500,V(0,300,0),V(0,1,0))]),AS),G4,'ijzer')
kpz=[box(-300,300,-470,-40,-190,190).cut(box(-245,245,-600,0,-135,135)),box(-190,190,-40,390,-300,300).cut(box(-135,135,-100,450,-245,245)),box(-205,205,-505,390,-205,205)]
zet('Askop - gietijzer',_tr(comp(kpz),AS),G4,'ijzer'); zet('Askop - witte randen',_tr(comp([box(-315,315,-485,-455,-205,205).cut(box(-255,255,-600,0,-145,145)),box(-205,205,-30,0,-315,315).cut(box(-145,145,-100,450,-255,255))]),AS),G4,'wit')
st=Polygon([(r*math.sin(a),r*math.cos(a)) for i in range(16) for r,a in[((175 if i%2==0 else 62),i*math.pi/8)]]); zet('Askop - blauw vlak',_tr(box(-200,200,-516,-500,-200,200),AS),G4,'molenblauw'); zet('Askop - ster',_tr(comp([pp(st,-530,-512),Part.makeSphere(62,V(0,-520,0))]),AS),G4,'goud')
VL=12.75
rol=lambda i:AS*App.Placement(V(0,0,0),App.Rotation(V(0,1,0),HOEK+90*i)).toMatrix()        # vier enden
yst=lambda i:-265. if i%2==0 else 175.           # buiten- en binnenroede
def end():
    """een end, lokaal: omhoog, van voren gezien; hekwerk rechts (+x), borden links; y=0 = hart van de roede"""
    b=lambda r:np.interp(r,[0,1200,VL*1000],[165,160,85]); d=lambda r:np.interp(r,[0,1200,VL*1000],[165,160,75]); tw=lambda r:math.radians(np.interp(r,[1700,4000,8000,12750],[19,13,5,-1.5]))      # zeeg: hek staat bij de as schuiner
    lo=Part.makeLoft([Part.makePolygon([V(-b(r),-d(r),r),V(b(r),-d(r),r),V(b(r),d(r),r),V(-b(r),d(r),r),V(-b(r),-d(r),r)]) for r in(0,1200,VL*1000)],True,True); HL=[]; ZL=[]; rs=np.arange(2050,12700,405.)
    pu=lambda r,x:A(x*math.cos(tw(r)),x*math.sin(tw(r)),r)                         # punt op het gewonden vlak, achterkant wijkt naar achteren
    for r in rs: HL.append(veeg([pu(r,-430),pu(r,2060)],PLAT(44,38)))
    for x in(560,1100,1640,2030): ZL.append(veeg([pu(r,x)+A(0,-30,0) for r in np.linspace(1980,12640,24)],PLAT(40,30)))
    # voorzoom met windborden: vier losse borden, wit met rode rand
    BD=[]; RR=[]
    for a,c1 in((2100,4650),(4700,7250),(7300,9850),(9900,12600)):
        g=[]
        for r in np.linspace(a,c1,6): g.append((pu(r,-130)+A(0,-20,0),pu(r,-470)+A(0,-135,0),pu(r,-505)+A(0,-140,0)))
        for (p,q,s1),(p2,q2,s2) in zip(g,g[1:]):
            for u,v,u2,v2,L_ in((p,q,p2,q2,BD),(q,s1,q2,s2,RR)):
                dk=A(0,22,0); L_+=[(u,v,v2),(u,v2,u2),(u+dk,v2+dk,v+dk),(u+dk,u2+dk,v2+dk),(v,v+dk,v2+dk),(v,v2+dk,v2),(u,u2+dk,u+dk),(u,u2,u2+dk)]
        for u,v in((g[0][0],g[0][2]),(g[-1][0],g[-1][2])): dk=A(0,22,0); BD+=[(u,v,v+dk),(u,v+dk,u+dk)]
    BK=[]
    for r in np.arange(2150,12600,405.): BK.append(veeg([pu(r,-120)+A(0,-52,0),pu(r,-500)+A(0,-172,0)],PLAT(42,26)))
    BD+=[t for x in BK for t in x]
    # zeil: lange halve, bol door de wind, schuine zijkant naar de top [F 1982]
    ZE=[]; n1,n2=26,9; G=np.zeros((n1+1,n2+1,3))
    for i in range(n1+1):
        r=2050+(10900-2050)*i/n1; w=np.interp(r,[2050,2600,6200,9400,10900],[1500,1960,1960,900,170]); r0=r
        for j in range(n2+1): x=150+(w-150)*j/n2; hol=(300*math.sin(math.pi*j/n2) if i==0 else 0); q=pu(r0+hol*(i==0),x); q[1]+=-72+12*math.sin(math.pi*j/n2)*math.sin(math.pi*min(1,i/n1*1.02))*.8; q[1]+=-9*math.sin(i*1.9+j*.6)*math.sin(math.pi*j/n2)-16*math.exp(-i/3.)*math.sin(j*2.1); G[i,j]=q
    for i in range(n1):
        for j in range(n2): a,b1,c1,d1=G[i,j],G[i,j+1],G[i+1,j+1],G[i+1,j]; ZE+=[(a,b1,c1),(a,c1,d1)]
    ZE=np.array(ZE); NA=[]                        # banen van het zeil, touwen over het zeil, kikkers op de roede
    for i in range(3,n1,3): NA.append(veeg(G[i]+A(0,-7,0),PLAT(26,5),vn=None))
    LI=[]
    for i in(5,10,15,20): LI.append(veeg(bez(G[i,-1]+A(0,-14,0),G[i,5]+A(0,-34,-120),A(40,-d(G[i,0,2])-22,G[i,0,2]-420),n=9),ROND(9,5)))
    KI_=[]
    for r in np.arange(2600,11200,850.): KI_+=[box(-16,16,-d(r)-62,-d(r)+4,r-15,r+15),box(-13,13,-d(r)-72,-d(r)-52,r-85,r+85)]
    for r in rs: KI_.append(box(-b(r)-9,b(r)+9,-34,34,r-34,r+34))                 # wiggen waar de heklatten door de roede gaan
    BO=[Part.makeSphere(21,V(x,-d(r)-20,r+q)) for r in(700,1500) for x in(-90,90) for q in(-0.,)]
    dk=A(0,14,0); tou=veeg(np.concatenate([G[:,-1]]),ROND(14,6)); tou2=veeg(G[:,0],ROND(12,6))
    kl=[box(-b(r)-18,b(r)+18,-d(r)-22,d(r)+22,r-30,r+30) for r in(700,1500)]
    return lo,comp(kl),np.concatenate(HL),np.concatenate(ZL),np.array(BD),np.array(RR),np.concatenate([ZE,(ZE+dk)[:,::-1]]),np.concatenate([tou,tou2]+LI),np.concatenate(NA),comp(KI_),comp(BO)
lo,kl,HL,ZL,BD,RR,ZE,TO,NA_,KK,BO=end(); ME=[rol(i)*schuif(0,yst(i),0) for i in range(4)]
reeks('Wiek - roede (4 enden)',lo,ME,G4,'molengroen'); reeks('Wiek - banden om de roede',kl,ME,G4,'zwart'); reeks('Wiek - kikkers en wiggen',KK,ME,G4,'hout'); reeks('Wiek - bouten',BO,ME,G4,'ijzer'); mesh('Wiek - zeilnaden',NA_,G4,'zeilnaad',ME)
for nm,T_,k in(('heklatten',HL,'houtlat'),('zoomlatten',ZL,'houtlat'),('windborden',BD,'gwit'),('windborden rode rand',RR,'vlagrood'),('zeil',ZE,'zeil'),('zeiltouw',TO,'touw')): mesh('Wiek - '+nm if nm!='zeil' else 'Wiek - Zeil',T_,G4,k,ME)
log('wieken')
# ================================================================ 5. staart: spruiten, schoren, staartbalk, kruilier [F]
YS1,ZS1,XS1=-900.,16020.,5650.; YS2,ZS2,XS2=2150.,16880.,3500.; VT=A(0,6750,5150)     # lange spruit, korte spruit, voet van de staart
zet('Lange spruit',_tr(box(-XS1,XS1,YS1-135,YS1+135,ZS1-150,ZS1+150),K0),G5,'molengroen'); zet('Korte spruit',_tr(box(-XS2,XS2,YS2-125,YS2+125,ZS2-135,ZS2+135),K0),G5,'molengroen')
reeks('Spruit - rode koppen',comp([box(XS1,XS1+16,YS1-135,YS1+135,ZS1-150,ZS1+150),box(XS2,XS2+16,YS2-125,YS2+125,ZS2-135,ZS2+135),box(-XS1-16,-XS1,YS1-135,YS1+135,ZS1-150,ZS1+150),box(-XS2-16,-XS2,YS2-125,YS2+125,ZS2-135,ZS2+135)]),[K0],G5,'vlagrood')
B0=A(0,2950,17350); sb=lambda t:B0+(VT-B0)*t; bal=[staaf(tuple(B0),tuple(sb(1.03)),270,300)]
zet('Staartbalk',_tr(comp(bal),K0),G5,'molengroen'); zet('Staartbalk - witte kop',_tr(comp([staaf(tuple(sb(-.012)),tuple(sb(0)),310,340),box(-260,260,2850,2960,17180,17330)]),K0),G5,'wit')
ub=(VT-B0)/np.linalg.norm(VT-B0); LB=np.linalg.norm(VT-B0); bs=[staaf(tuple(B0+ub*(LB*t-45)),tuple(B0+ub*(LB*t+45)),300,330) for t in(.12,.30,.62,.68,.90,.96)]; zet('Staartbalk - ijzeren banden',_tr(comp(bs),K0),G5,'ijzer')
nb=np.cross(ub,A(1,0,0)); nb=nb if nb[1]>0 else -nb; zet('Staartbalk - klimklampen',_tr(comp([staaf(tuple(B0+ub*(LB*t)+nb*165-A(230,0,0)),tuple(B0+ub*(LB*t)+nb*165+A(230,0,0)),55,70) for t in np.arange(.07,.60,.033)]),K0),G5,'bakhout')
def schoor(o,d,b): o,d=A(*o),A(*d); u=(o-d)/np.linalg.norm(o-d); return staaf(tuple(o+u*330),tuple(d),b,b),staaf(tuple(o+u*330),tuple(o+u*352),b+60,b+60)
sc=[];kp_=[]
for e in(-1,1):
    a,b=schoor((e*(XS1-260),YS1+230,ZS1),tuple(sb(.94)+A(e*190,-60,0)),205); sc.append(a); kp_.append(b); a,b=schoor((e*(XS2-240),YS2+215,ZS2),tuple(sb(.66)+A(e*180,-40,0)),185); sc.append(a); kp_.append(b)
zet('Schoren',_tr(comp(sc),K0),G5,'molengroen'); zet('Schoren - witte deksels',_tr(comp(kp_),K0),G5,'wit')
v=VT; zet('Kruilier - wangen',_tr(comp([box(-330,-230,v[1]-420,v[1]+420,v[2]-420,v[2]-130),box(230,330,v[1]-420,v[1]+420,v[2]-420,v[2]-130),box(-330,330,v[1]-440,v[1]-330,v[2]-330,v[2]-180),box(-330,330,v[1]+330,v[1]+440,v[2]-330,v[2]-180),box(-170,170,v[1]-160,v[1]+160,v[2]-160,v[2]+140)]),K0),G5,'bakhout')
kw=[Part.makeCylinder(75,760,V(-380,v[1]+60,v[2]-560),V(1,0,0))]+[_tr(box(-22,22,-520,520,-22,22),App.Placement(V(-430,v[1]+60,v[2]-560),App.Rotation(V(1,0,0),a)).toMatrix()) for a in(20,80,140)]; zet('Kruilier - haspel',_tr(comp(kw),K0),G5,'hout')
kt=[]                                            # ketting van paal tot paal rond de belt, en bouten in de spruiten
sb_=[]
for x0,y0,z0,b0,h0 in((XS1,YS1,ZS1,135,150),(XS2,YS2,ZS2,125,135)):
    for e in(-1,1):
        for q in(260,420): sb_.append(Part.makeCylinder(30,2*b0+60,V(e*(x0-q),y0-b0-30,z0),V(0,1,0)))
        for q in(120,900): sb_.append(box(e*(x0-q)-32,e*(x0-q)+32,y0-b0-9,y0+b0+9,z0-h0-9,z0+h0+9))
zet('Spruiten - beslag',_tr(comp(sb_),K0),G5,'ijzer')
ktp=[tuple(A(120,v[1]+60,v[2]-600)),(900,7000,4500),(1850,7010,4330)]; mesh('Kruiketting',veeg(bez(*ktp,n=14),ROND(16,6)),G5,'ijzer',[K0])
# vangstok (wipstok) rood-wit met vangtouw, vlaggenstok met vlag [F 2009]
wq=A(600,2700,17020); wd=A(.03,.997,.075); wd/=np.linalg.norm(wd); LW=4300.; sg=[(i,staaf(tuple(wq+wd*(700+i*400)),tuple(wq+wd*(700+(i+1)*400)),105,105)) for i in range(9)]
zet('Wipstok - rood',_tr(comp([s_ for i,s_ in sg if i%2==0]),K0),G5,'vlagrood'); zet('Wipstok - wit',_tr(comp([s_ for i,s_ in sg if i%2]+[staaf(tuple(wq),tuple(wq+wd*700),110,110)]),K0),G5,'wit')
e_=wq+wd*4220; mesh('Vangtouw',np.concatenate([veeg(bez(e_,e_+A(-20,-60,-5200),(330,v[1]+260,v[2]+500),n=16),ROND(13,6)),veeg(bez((-XS2+500,YS2,ZS2-130),(-XS2+560,YS2+40,12000),(-XS2+1000,YS2+1200,9600),n=10),ROND(9,6)),veeg(bez((XS2-500,YS2,ZS2-130),(XS2-560,YS2+40,12000),(XS2-1000,YS2+1200,9600),n=10),ROND(9,6))]),G5,'touw',[K0])
zet('Vlaggenstok',_tr(comp([Part.makeCone(42,24,3500,V(-560,3080,16500)),Part.makeSphere(50,V(-560,3080,20020))]),K0),G5,'wit')
vg=np.zeros((17,8,3))                            # vlag waait van de wind af, in de staartrichting
for i in range(17):
    for j in range(8): s_=i/16; vg[i,j]=A(-560+150*math.sin(s_*7.)*s_**.6,3105+2050*s_*.97,19880-1250*j/7*(1-.0*s_)-330*s_**1.5)
for k,(a,b) in enumerate(((0,2),(2,5),(5,7))):
    f=[]
    for i in range(16):
        for j in range(a,b): f+=[(vg[i,j],vg[i+1,j],vg[i+1,j+1]),(vg[i,j],vg[i+1,j+1],vg[i,j+1])]
    f=np.array(f); mesh('Vlag - %s'%('rood','wit','blauw')[k],np.concatenate([f,(f+A(6,0,0))[:,::-1]]),G5,('vlagrood','wit','vlagblauw')[k],[K0])
log('staart')
# ================================================================ 6. erf [O][A]
def vlkp(nm,P,z0,z1,kl): zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g_.exterior]+list(g_.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g_ in getattr(P,'geoms',[P]) if g_.geom_type=='Polygon' and g_.area>.05]),G6,kl)
pad_=shapely.LineString([wer(0,-7.9),wer(0,-14),wer(.6,-19),wer(2.5,-26),wer(3.2,-33)]).buffer(1.7); vlkp('Erf - oprit',pad_,-.4,.03,'klinker')
ur=(.629,-.777); nr_=(.777,.629); wg=lambda a,p:(-20+ur[0]*a+nr_[0]*p,-26+ur[1]*a+nr_[1]*p)       # langs en dwars op de straat
hb=[]
for a0,a1 in((-3.,10.3),(16.4,27.)):
    n=int((a1-a0)*1500); t=rb.uniform(a0,a1,n); k=rb.integers(0,3,n); u=np.where(k==0,-.35,np.where(k==1,.35,rb.uniform(-.35,.35,n)))+rb.normal(0,.03,n); z=np.where(k==2,1.3,rb.uniform(0,1.3,n))+rb.normal(0,.03,n); x,y=wg(t,5.6+u); p=np.stack([x,y,z],-1); a=rb.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,rb.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; w=(.05*rb.uniform(.6,1.3,n))[:,None]; q=[p-a*w,p-b*w*.6,p+a*w,p+b*w*.6]; hb.append(np.concatenate([np.stack([q[0],q[1],q[2]],1),np.stack([q[0],q[2],q[3]],1)])*1000)
mesh('Haag aan de straat',np.concatenate(hb),G6,'haagblad'); rh=math.degrees(math.atan2(ur[1],ur[0]))
PL=[App.Placement(V(*[1000*v for v in wg(a,5.6)],0),App.Rotation(V(0,0,1),rh)).toMatrix() for a in(10.75,15.95)]; reeks('Hekpaal',box(-110,110,-110,110,0,1330),PL,G6,'zwart'); reeks('Hekpaal - witte band',box(-122,122,-122,122,1330,1450),PL,G6,'gwit'); reeks('Hekpaal - rode kop',comp([box(-135,135,-135,135,1450,1560),veelvlak([[(-120,-120,1560),(120,-120,1560),(120,120,1560),(-120,120,1560)]]+[[(a,b,1560),(c1,d,1560),(0,0,1690)] for a,b,c1,d in((-120,-120,120,-120),(120,-120,120,120),(120,120,-120,120),(-120,120,-120,-120))])]),PL,G6,'vlagrood')
veelvlak_lat=lambda x: pp(Polygon([(x-42,120),(x+42,120),(x+42,1180),(x,1250),(x-42,1180)]),-14,14)
hek_=comp([veelvlak_lat(x) for x in np.arange(60,2350,96)]+[box(10,2380,14,60,z,z+110) for z in(260,960)]); zet('Hek links (open)',_tr(hek_,App.Placement(V(*[1000*v for v in wg(10.9,5.75)],0),App.Rotation(V(0,0,1),rh+78)).toMatrix()),G6,'mgroen'); zet('Hek rechts (open)',_tr(hek_,App.Placement(V(*[1000*v for v in wg(15.8,5.75)],0),App.Rotation(V(0,0,1),rh+100)).toMatrix()),G6,'mgroen')
def steenp(x,y,z,kx,ky): return App.Placement(V(*[1000*v for v in wer(x,y)],z*1000),App.Rotation(V(kx,ky,0),18)).toMatrix()
ms=Part.makeCylinder(700,300,V(0,0,-120)).cut(Part.makeCylinder(170,400,V(0,0,-150))); ms=ms.cut([_tr(box(190,720,-14,14,165,190),App.Placement(V(),App.Rotation(V(0,0,1),a)).toMatrix()) for a in range(0,360,20)]); zet('Molensteen naast de poort',_tr(ms,steenp(-3.5,-12.9,float(Zi((-12.9,-3.5)))+.12,1,.2)),G6,'hardsteen')
zet('Paaltjeshek op de belt',_tr(comp([box(x*1000-24,x*1000+24,-14320,-14280,float(Zi((-14.3,x)))*1000-150,float(Zi((-14.3,x)))*1000+820) for x in np.arange(-11.5,-5.6,.13)]+[box(-11500,-5600,-14280,-14262,z,z+30) for z in(600,)]),MP),G6,'bakhout')
opslaan()

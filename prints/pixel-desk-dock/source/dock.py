"""Pixel desk dock: the CAD model (CadQuery). Units are millimetres.

X = width, Y = depth (front is negative), Z = up.
Writes one STL per part, plus STEP files, to source/build/. Then run export.py.
"""
import cadquery as cq, json, math, pathlib, trimesh
HERE=pathlib.Path(__file__).parent; OUT=HERE/'build'; OUT.mkdir(exist_ok=True)
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity
A=math.radians(70); u=(math.cos(A),math.sin(A)); n=(-math.sin(A),math.cos(A))
S=(10,34); CX=-41; BX=40; BY=6; H=95
Vn=cq.Vector(0,n[0],n[1])
def P(a,b): return (S[0]+u[0]*a+n[0]*b, S[1]+u[1]*a+n[1]*b)   # a: up the phone, b: out of the screen
def prism(pts,w,cx): return cq.Workplane('YZ',origin=(cx-w/2,0,0)).polyline(pts).close().extrude(w)
def rbox(x,y,z,w,d,h,r): return cq.Workplane('XY',origin=(x,y,z)).rect(w,d).extrude(h).edges('|Z').fillet(r)
# --- body
base=rbox(0,-1,0,166,118,14,22).faces('>Z').edges().fillet(2.5).faces('<Z').edges().chamfer(.8)
block=rbox(0,7.5,8,160,51,26,14).faces('>Z').edges().fillet(3)
ped=prism([(-14,28),(-14,34),P(5,22),P(5,18),P(0,18),P(0,-2),(28,28)],74,CX)
back=prism([(8,26),P(0,0),P(H,0),P(H,-6),(29,26)],58,CX)
mask=(cq.Workplane(cq.Plane(origin=(CX,S[0],S[1]),xDir=(1,0,0),normal=Vn)).center(0,(H-60)/2).rect(58,H+60)
      .extrude(60,both=True).edges(cq.selectors.ParallelDirSelector(Vn)).fillet(16))
back=back.intersect(mask)
def tryf(w,sel,rs,l):
    for r in rs:
        try:
            x=w.edges(sel).fillet(r)
            if x.val().isValid(): print(l,'fillet',r); return x
        except Exception: pass
    print(l,'NO fillet'); return w
B=cq.selectors.BoxSelector
back=tryf(back,B((-100,-60,45),(100,90,200)),(1.8,1.2,.8),'back')
ped=tryf(ped,B((-100,-16,42),(100,-5,60)),(1.6,1,.6),'lip')
body=base.union(block).union(back).union(ped)
# --- cuts
SH={'phone':28,'buds':25}                       # height of the shoulder each plug holder screws up against
c=cq.Workplane('XY')
def cbox(x,y0,y1,z0,z1,w): return cq.Workplane('XY').box(w,y1-y0,z1-z0,centered=(True,False,False)).translate((x,y0,z0))
cuts=[cbox(CX,-14,19,-1,SH['phone'],42),cbox(BX,-5,21,-1,SH['buds'],42),
      cbox(CX,10,66,-1,8,7),cbox(BX,16,66,-1,8,7),
      prism([P(6,-.4),P(6,13.6),P(-16,13.6),P(-16,-.4)],19,CX),
      cbox(BX,BY-7,BY+7,20,40,19),
      prism([P(.01,3),P(.01,10),P(-2.5,10),P(-2.5,3)],90,CX),
      rbox(BX,BY,31,75,37,10,16)]
for x,y,z in ((CX,-.7,SH['phone']),(BX,BY,SH['buds'])):
    cuts.append(cq.Workplane('XY',origin=(0,0,z-.01)).pushPoints([(x-15,y),(x+15,y)]).circle(1.3).extrude(6.5 if z>26 else 5.6))
cuts.append(cq.Workplane('XY').pushPoints([(-66,-42),(66,-42),(-70,40),(70,40)]).circle(5.25).extrude(.8))
for k in cuts: body=body.cut(k)
# --- plug holders: a flange that screws up into the bay, plus a collar that
#     reaches up through the plug opening (local origin: middle of the flange underside)
SCREW_Z=5.8   # side screw 3.2 mm below the flange top (was 4.5)
def holder(tilt):
    b=rbox(0,0,0,38,18,9,3)
    if tilt:
        # local origin: flange bottom z=19, y=-.7 in the dock. Tower follows the phone axis up to the seat
        t=prism([P(.3,1.2),P(.3,11.8),P(-14,11.8),P(-14,1.2)],18.2,CX).edges(cq.selectors.ParallelDirSelector(cq.Vector(0,*u))).fillet(1.5)
        t=t.intersect(cq.Workplane('XY').box(200,200,100,centered=(True,True,False)).translate((0,0,27))).translate((-CX,.7,-19))
        cav=cq.Workplane('XY').rect(13,7.6).extrude(60,both=True).edges('|Z').fillet(1.8).rotate((0,0,0),(1,0,0),-20).translate((0,0,4.5))
    else:
        t=rbox(0,0,8,18.2,10.6,31-16-8+1.0,1.5)
        cav=cq.Workplane('XY').rect(13,7.6).extrude(60,both=True).edges('|Z').fillet(1.8)
    b=b.union(t).cut(cav)
    for x in(-15,15):
        b=b.cut(cq.Workplane('XY',origin=(x,0,-1)).slot2D(9.9 if tilt else 6.6,3.5,90).extrude(11))
        b=b.cut(cq.Workplane('XY',origin=(x,0,-1)).slot2D(12.8 if tilt else 9.4,6.4,90).extrude(5))
    return b.cut(cq.Workplane('XZ',origin=(0,12,SCREW_Z)).circle(1.35).extrude(12))
hp,hb=holder(True),holder(False)
# --- white ring that centres the buds case
def collar(w,d,r):
    k=rbox(BX,BY,31,74.6,36.6,10,15.8).faces('>Z').edges().fillet(1)
    return k.cut(rbox(BX,BY,30,w,d,20,r))
ring_=collar(57,33.4,16.2)   # opening for a Spigen Lock Fit case; use collar(52,26.8,13) for bare buds
# --- coastline inlay (Natural Earth 110m)
t=json.load(open(HERE/'land-110m.json')); s,tr=t['transform']['scale'],t['transform']['translate']
arcs=[]
for a in t['arcs']:
    x=y=0;o=[]
    for d in a: x+=d[0];y+=d[1];o.append((x*s[0]+tr[0],y*s[1]+tr[1]))
    arcs.append(o)
def ring(r):
    o=[]
    for i in r: a=arcs[i] if i>=0 else arcs[~i][::-1]; o+=a[1:] if o else a
    return o
_r=ring
def ring(r):   # keep outlines that cross the date line in one piece
    o=_r(r); q=[o[0]]
    for x,y in o[1:]:
        while x-q[-1][0]>180: x-=360
        while x-q[-1][0]<-180: x+=360
        q.append((x,y))
    return [(x+360,y) for x,y in q] if min(x for x,y in q)<-181 else q
polys=[Polygon(ring(p[0]),[ring(h) for h in p[1:]]).buffer(0) for g in t['objects']['land']['geometries'] for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']])]
k=112/345
polys=[g for p in polys for g in getattr(p,'geoms',[p]) if g.centroid.y>-58 and g.centroid.y<72.5 and g.bounds[1]>-57]
land=affinity.scale(unary_union(polys).intersection(box(-169,-57,190,79)),k,k*.8,origin=(0,0))
b=land.bounds; land=affinity.translate(land,-(b[0]+b[2])/2,-38.3-(b[1]+b[3])/2)
land=unary_union([p for p in land.geoms if p.area>1]).buffer(.35).buffer(-.35).simplify(.15)
glow=land.buffer(1.0).simplify(.05).difference(land)
glow=glow.buffer(-.2).buffer(.2).simplify(.04)
print('map bounds',[round(v,1) for v in glow.bounds])
sol=[]
for p in getattr(glow,'geoms',[glow]):
    if p.area<1: continue
    f=lambda c:cq.Workplane('XY',origin=(0,0,13.4)).polyline(list(c)[:-1]).close().extrude(.6)
    w=f(p.exterior.coords)
    for h in p.interiors:
        if Polygon(h).area>.3: w=w.cut(f(h.coords))
    sol+=w.solids().vals()
ink=cq.Workplane(cq.Compound.makeCompound(sol)); body=body.cut(ink)
parts={'body':body,'map':ink,'holder-phone':hp,'holder-buds':hb,'ring':ring_}
for nm,o in parts.items():
    fine=.03 if nm.startswith('holder') else .04
    cq.exporters.export(o,str(OUT/f'{nm}.stl'),tolerance=fine,angularTolerance=.15)
    m=trimesh.load(OUT/f'{nm}.stl'); m.merge_vertices()
    print(nm,'solids',o.solids().size(),'cm3',round(m.volume/1000,1),m.bounds.round(1).tolist())
for nm in('body','holder-phone','holder-buds','ring'): cq.exporters.export(parts[nm],str(OUT/f'{nm}.step'))

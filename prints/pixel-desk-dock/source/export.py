"""Turns the STLs from dock.py into the print files and the web preview.

Writes ../files/*.3mf, ../files/stl/*.stl, ../files/step/*.step and ../model.js
"""
import base64, json, pathlib, shutil, zipfile
import numpy as np, trimesh
HERE=pathlib.Path(__file__).parent; B=HERE/'build'; ROOT=HERE.parent
# position of each holder in the assembled dock
AT={'holder-phone':(-41,.2,19),'holder-buds':(40,6,16)}
NAMES={'body':'dock_body_blue','map':'dock_map_white','holder-phone':'plug_holder_phone_blue','holder-buds':'plug_holder_buds_blue','ring':'buds_ring_white'}
LABEL={'body':'dock body - BLUE','map':'world map - WHITE','holder-phone':'plug holder, phone - BLUE','holder-buds':'plug holder, buds - BLUE','ring':'buds ring - WHITE'}
WHITE={'map','ring'}
def clean(m):
    """Round to 0.01 mm and drop the doubled or zero-area triangles that leaves behind."""
    q=trimesh.Trimesh(np.round(m.vertices*100),m.faces,process=False)
    for _ in range(4):
        q.merge_vertices(); f=q.faces; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
        _u,inv,c=np.unique(np.sort(f,1),axis=0,return_inverse=True,return_counts=True); f=f[c[inv.ravel()]==1]
        q=trimesh.Trimesh(q.vertices,f,process=False); q.remove_unreferenced_vertices()
    assert q.is_watertight
    return q
M,web={},{}
for n in NAMES:
    m=trimesh.load(B/f'{n}.stl'); m.merge_vertices(); m.apply_translation(AT.get(n,(0,0,0))); q=clean(m)
    v,f=q.vertices.astype('<i2'),q.faces.astype('<u2'); assert len(v)<65536
    web[n]=[base64.b64encode(v.tobytes()).decode(),base64.b64encode(f.tobytes()).decode()]
    q.apply_scale(.01)
    if n not in('body','map'):  # centre the small parts and put them on the plate
        lo,hi=q.bounds; q.apply_translation([-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]])
    M[n]=q; print(n,'closed mesh, cm3',round(q.volume/1000,2))
(ROOT/'model.js').write_text('window.MODEL='+json.dumps(web)+';\n')
for d in('stl','step'): (ROOT/'files'/d).mkdir(parents=True,exist_ok=True)
for n,f in NAMES.items():
    M[n].export(ROOT/'files/stl'/f'{f}.stl')
    if (B/f'{n}.step').exists(): shutil.copy(B/f'{n}.step',ROOT/'files/step'/f'{f}.step')
def write(path,parts,joined=None):
    T='1 0 0 0 1 0 0 0 1'
    o='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Pixel desk dock</metadata><resources><basematerials id="1"><base name="Blue PLA" displaycolor="#0A2989"/><base name="White PLA" displaycolor="#FFFFFF"/></basematerials>'
    items=''
    for i,(n,at) in enumerate(parts.items(),2):
        m=M[n]
        o+=f'<object id="{i}" name="{LABEL[n]}" type="model" pid="1" pindex="{int(n in WHITE)}"><mesh><vertices>'+''.join('<vertex x="%.2f" y="%.2f" z="%.2f"/>'%tuple(v) for v in m.vertices)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(t) for t in m.faces)+'</triangles></mesh></object>'
        if at: items+=f'<item objectid="{i}" transform="{T} {at[0]} {at[1]} 0"/>'
    if joined:
        o+='<object id="20" name="dock" type="model"><components>'+''.join(f'<component objectid="{i}"/>' for i in range(2,2+len(parts)))+'</components></object>'
        items=f'<item objectid="20" transform="{T} {joined[0]} {joined[1]} 0"/>'
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',o+f'</resources><build>{items}</build></model>')
write(ROOT/'files/A_small_parts.3mf',{'holder-phone':(104,28),'holder-buds':(152,28),'ring':(128,64)})
write(ROOT/'files/B_dock.3mf',{'body':None,'map':None},joined=(128,72))

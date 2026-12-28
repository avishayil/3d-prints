"""Packs the printed parts for the web page: writes ../model.js from ../files."""
import base64, json, pathlib, numpy as np, trimesh
ROOT=pathlib.Path(__file__).resolve().parent.parent
b=lambda x: base64.b64encode(x).decode()
out={}
for n in('nuki_cover','fit_gauge'):
    m=trimesh.load(ROOT/f'files/stl/{n}.stl')
    out[n]={'tri':b(np.round(m.triangles.reshape(-1)*100).astype('<i2').tobytes()),'file':b((ROOT/f'files/{n}.3mf').read_bytes())}
(ROOT/'model.js').write_text('window.MODEL='+json.dumps(out)+';\n')

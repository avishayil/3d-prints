// The door, the lock (simplified) and the printed parts. Shared by the page and the illustrations.
// Millimetres. The door's face is z=0, the room is +z, up is +y, and the lock's axis is x=y=0.
window.ROSETTE=(T,mat,add)=>{
const PI=Math.PI,G=()=>new T.Group();
const part=(n,t,m)=>{const q=new Int16Array(Uint8Array.from(atob(MODEL[n].tri),c=>c.charCodeAt(0)).buffer),p=new Float32Array(q.length);
 for(let i=0;i<q.length;i+=3){p[i]=-q[i]/100;p[i+1]=q[i+1]/100;p[i+2]=t-q[i+2]/100} // turned round: "UP" faces the door
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.computeVertexNormals();return add(g,m)};
const cyl=(r1,r2,z0,z1,m,seg=72)=>add(new T.CylinderGeometry(r2,r1,z1-z0,seg).rotateX(PI/2).translate(0,0,(z0+z1)/2),m);
const ring=(r0,r1,z0,z1,m)=>{const s=new T.Shape();s.absarc(0,0,r1,0,PI*2);const h=new T.Path();h.absarc(0,0,r0,0,PI*2,true);s.holes.push(h);return add(new T.ExtrudeGeometry(s,{depth:z1-z0,bevelEnabled:false,curveSegments:48}).translate(0,0,z0),m)};
const grp=(...o)=>{const g=G();g.add(...o);return g};
return {
 cover:m=>part('nuki_cover',6,m), gauge:m=>part('fit_gauge',1,m),
 door(){const s=new T.Shape();s.moveTo(-150,-130);s.lineTo(88,-130);s.lineTo(88,150);s.lineTo(-150,150);s.closePath();
  const h=new T.Path();h.absarc(0,-5,30,-PI*.32,-PI*.68,false);h.closePath();s.holes.push(h);
  const mark=ring(34.3,35.3,0,.12,mat('mark'));mark.position.y=-4.5;
  const back=cyl(33,33,-39,-38,mat('hole'));back.position.y=-5;
  const wall=add(new T.CylinderGeometry(31,31,37,64,1,true).rotateX(PI/2).translate(0,-5,-19),mat('hole',{side:T.BackSide}));
  const plate=grp(cyl(26,24.5,0,7,mat('steel')),cyl(11,10,7,34,mat('steel')));plate.position.set(0,88.5,0);
  const lever=add(new T.CapsuleGeometry(8.5,92,10,28).rotateZ(PI/2).translate(-46,88.5,40),mat('steel'));
  return grp(add(new T.ExtrudeGeometry(s,{depth:40,bevelEnabled:false,curveSegments:64}).translate(0,0,-40),mat('door')),mark,back,wall,plate,lever)},
 cylinder(){const s=new T.Shape(),a=Math.asin(5/8.5);s.absarc(0,0,8.5,-PI/2+a,PI*1.5-a,false);s.lineTo(-5,-19.5);s.absarc(0,-19.5,5,PI,PI*2,false);s.closePath();
  return add(new T.ExtrudeGeometry(s,{depth:44,bevelEnabled:false,curveSegments:32}).translate(0,0,-37),mat('brass'))},
 plate:()=>grp(ring(4,20,7,8.4,mat('steel'))),
 screw:()=>grp(cyl(1.8,1.8,-6,8.4,mat('dark'),24),cyl(4,4,8.4,11,mat('dark'),32)),
 adapter(){const s=new T.Shape();for(let i=0;i<40;i++){const r=i%2?11.4:13,t=i*PI/20;s[i?'lineTo':'moveTo'](r*Math.cos(t),r*Math.sin(t))}s.closePath();return add(new T.ExtrudeGeometry(s,{depth:8,bevelEnabled:false}).translate(0,0,11),mat('yellow'))},
 body:()=>grp(ring(21,28,8,9,mat('dark')),ring(21,28.5,9,22,mat('white')),cyl(28.5,28.5,22.6,60,mat('steel'),96),cyl(28.5,26.5,60,62,mat('steel'),96),cyl(26.5,26.5,12.5,22.6,mat('dark')),ring(19,20,62,62.4,mat('dark')))
}};

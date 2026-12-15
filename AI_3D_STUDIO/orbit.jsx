import React from "react";
import {registerRoot,Composition,AbsoluteFill,useCurrentFrame,useVideoConfig} from "remotion";
import * as T from "three";
import {gsap} from "gsap";

export function Orbit(){
 const f=useCurrentFrame(), {durationInFrames}=useVideoConfig();
 const angle=2*Math.PI*f/durationInFrames;
 const cam=new T.PerspectiveCamera(42,9/16,0.1,100);
 cam.position.z=8; cam.updateMatrixWorld();
 const points=Array.from({length:48},(_,i)=>{
   const a=i*Math.PI/12, r=1+0.22*Math.sin(3*a);
   const v=new T.Vector3(r*Math.cos(a),r*Math.sin(a),.58*Math.sin(3*a)+.24*(i%2))
    .applyEuler(new T.Euler(.6,angle,.4));
   const z=v.z;
   v.project(cam);
   return {x:270*(1+v.x),y:480*(1-v.y),z,i};
 });
 return <AbsoluteFill style={{background:"radial-gradient(#123943,#040b15)"}}>
 <svg viewBox="0 0 540 960">
 <defs><radialGradient id="orb" cx="30%" cy="25%" r="80%"><stop stopColor="white"/><stop offset=".35" stopColor="#52ebdc"/><stop offset="1" stopColor="#065667"/></radialGradient></defs>
 {points.map((p,i)=><line key={i} x1={p.x} y1={p.y} x2={points[(i+1)%48].x} y2={points[(i+1)%48].y} stroke="#63daca" strokeOpacity=".44" strokeWidth="2"/>)}
 {points.sort((a,b)=>a.z-b.z).map(p=><circle key={p.i} cx={p.x} cy={p.y} r={8+3*p.z+gsap.parseEase("sine.inOut")((1+Math.cos(angle*2))/2)*3} fill="url(#orb)"/>)}
 </svg></AbsoluteFill>;
}
const Root=()=> <Composition id="Orbit" component={Orbit} durationInFrames={120} fps={30} width={540} height={960}/>;
registerRoot(Root);

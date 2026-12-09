// CIE 1931 2° colour matching functions, Wyman–Sloan–Shirley 2013 multi-lobe fit (AMBER: a fit, not the tables)
const g=(x,m,a,b)=>{const s=x<m?a:b;return Math.exp(-0.5*((x-m)/s)**2)};
const xb=l=>1.056*g(l,599.8,37.9,31.0)+0.362*g(l,442.0,16.0,26.7)-0.065*g(l,501.1,20.4,26.2);
const yb=l=>0.821*g(l,568.8,46.9,40.5)+0.286*g(l,530.9,16.3,31.1);
const zb=l=>1.217*g(l,437.0,11.8,36.0)+0.681*g(l,459.0,26.0,13.8);
const xy=l=>{const X=xb(l),Y=yb(l),Z=zb(l),s=X+Y+Z;return [X/s,Y/s]};
const W=[0.3127,0.3290];                                   // D65 white
const lin=c=>{c/=255;return c<=0.04045?c/12.92:((c+0.055)/1.055)**2.4};
const toXY=([r,g_,b])=>{const R=lin(r),G=lin(g_),B=lin(b);const X=.4124*R+.3576*G+.1805*B,Y=.2126*R+.7152*G+.0722*B,Z=.0193*R+.1192*G+.9505*B,s=X+Y+Z;return [X/s,Y/s]};
const cross=(a,b)=>a[0]*b[1]-a[1]*b[0], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
// does the ray W + t*d (t>0) cross the spectral locus? scan segments 380..700
function hitLocus(d){ let best=null; for(let l=380;l<700;l+=0.5){const p=xy(l),q=xy(l+0.5),e=sub(q,p),den=cross(d,e);if(Math.abs(den)<1e-12)continue;
  const w=sub(p,W),t=cross(w,e)/den,u=cross(w,d)/den;if(t>0&&u>=0&&u<=1&&(!best||t<best.t))best={t,l:l+0.5*u};} return best;}
const lp=[xy(380),xy(700)];
console.log('spectral ends  380nm',lp[0].map(v=>v.toFixed(4)).join(','),'  700nm',lp[1].map(v=>v.toFixed(4)).join(','));
for(const [name,rgb] of [['purple #800080',[128,0,128]],['magenta #ff00ff',[255,0,255]],['rebeccapurple #663399',[102,51,153]],['violet-ish #7f00ff',[127,0,255]],['red #ff0000',[255,0,0]]]){
  const P=toXY(rgb), d=sub(P,W), dom=hitLocus(d), comp=hitLocus([-d[0],-d[1]]);
  console.log(name.padEnd(22),'xy',P.map(v=>v.toFixed(4)).join(','),' dominant λ:',dom?dom.l.toFixed(1)+' nm':'NONE (line of purples)',' complementary λ:',comp?comp.l.toFixed(1)+' nm':'none');
}
// Tyrian purple: 6,6'-dibromoindigo C16H8Br2N2O2 molar mass
const m={C:12.011,H:1.008,Br:79.904,N:14.007,O:15.999};console.log('C16H8Br2N2O2 M =',(16*m.C+8*m.H+2*m.Br+2*m.N+2*m.O).toFixed(2),'g/mol');
console.log('--- fit check vs standard 1931 chromaticities (from memory, AMBER) ---');
for(const [l,x,y] of [[450,.1566,.0177],[500,.0082,.5384],[550,.3016,.6923],[600,.6270,.3725],[650,.7260,.2740]]){const p=xy(l);console.log(l,'fit',p.map(v=>v.toFixed(4)).join(','),' std',x,y,' Δ',Math.hypot(p[0]-x,p[1]-y).toFixed(4))}
// rebuilt locus: std ends pinned, fit in the middle
const LO=[0.1741,0.0050], HI=[0.7347,0.2653];
const locus=[LO]; for(let l=445;l<=650;l+=1) locus.push(xy(l)); locus.push(HI);
const lam=i=> i===0?380: i===locus.length-1?700: 444+i;
function hit2(d){let best=null;for(let i=0;i+1<locus.length;i++){const p=locus[i],e=sub(locus[i+1],p),den=cross(d,e);if(Math.abs(den)<1e-12)continue;const w=sub(p,W),t=cross(w,e)/den,u=cross(w,d)/den;if(t>0&&u>=0&&u<=1&&(!best||t<best.t))best={t,l:lam(i)+u*(lam(i+1)-lam(i))};}return best;}
for(const [name,rgb] of [['purple #800080',[128,0,128]],['rebeccapurple #663399',[102,51,153]],['violet-ish #7f00ff',[127,0,255]],['red #ff0000',[255,0,0]],['blue #0000ff',[0,0,255]]]){
 const P=toXY(rgb),d=sub(P,W),dom=hit2(d),comp=hit2([-d[0],-d[1]]);
 console.log('v2',name.padEnd(22),' dominant:',dom?dom.l.toFixed(1)+' nm':'NONE → line of purples',' complementary:',comp?comp.l.toFixed(1)+' nm':'none');}

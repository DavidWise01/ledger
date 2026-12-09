const g=(x,m,a,b)=>{const s=x<m?a:b;return Math.exp(-0.5*((x-m)/s)**2)};
const XB=l=>1.056*g(l,599.8,37.9,31)+0.362*g(l,442,16,26.7)-0.065*g(l,501.1,20.4,26.2);
const YB=l=>0.821*g(l,568.8,46.9,40.5)+0.286*g(l,530.9,16.3,31.1);
const ZB=l=>1.217*g(l,437,11.8,36)+0.681*g(l,459,26,13.8);
const lin=c=>{c/=255;return c<=0.04045?c/12.92:((c+0.055)/1.055)**2.4};
const R=lin(128),B=lin(128);const P=[.4124*R+.1805*B,.2126*R+.0722*B,.0193*R+.9505*B];   // #800080 XYZ
const L=549.1, M=[XB(L),YB(L),ZB(L)];
// k s.t. chromaticity of P + k*M = D65; solve x-coordinate equation then check y
const WP=[0.3127,0.3290];
const chrom=v=>{const s=v[0]+v[1]+v[2];return[v[0]/s,v[1]/s]};
let lo=0,hi=10;for(let i=0;i<200;i++){const k=(lo+hi)/2,c=chrom(P.map((v,j)=>v+k*M[j]));(c[1]<WP[1])?lo=k:hi=k;}
const k=(lo+hi)/2,c=chrom(P.map((v,j)=>v+k*M[j]));
console.log('Porphyra #800080 XYZ',P.map(v=>v.toFixed(4)).join(','),' Y',P[1].toFixed(4));
console.log('k =',k.toFixed(5),' mix xy',c.map(v=>v.toFixed(5)).join(','),' D65',WP.join(','),' miss',Math.hypot(c[0]-WP[0],c[1]-WP[1]).toExponential(2));
console.log('luminance share: Porphyra',(P[1]/(P[1]+k*M[1])*100).toFixed(1)+'%  Mimzy',(k*M[1]/(P[1]+k*M[1])*100).toFixed(1)+'%');
let best=0,bl=0;for(let l=500;l<=600;l+=0.1){if(YB(l)>best){best=YB(l);bl=l}}console.log('fit ȳ peak',bl.toFixed(1),'nm; ȳ(549.1)/peak',(YB(549.1)/best).toFixed(3));
const m={C:12.011,H:1.008,Mg:24.305,N:14.007,O:15.999};console.log('chlorophyll a C55H72MgN4O5 M =',(55*m.C+72*m.H+m.Mg+4*m.N+5*m.O).toFixed(2));

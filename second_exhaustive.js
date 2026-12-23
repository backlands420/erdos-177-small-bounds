// exhaustive DFS (no SAT). class walk: a=S-min,b=max-S, need a+b<=h. x0=+1 by symmetry
const h=process.argv[2].split(',').map(Number),lim=+process.argv[3]*1000,m=h.length;
const M=400,off=[];let K=0;for(let d=1;d<=m;d++){off.push(K);K+=d}
const a=new Int8Array(K),b=new Int8Array(K);let nodes=0,best=0,t0=Date.now(),cnt=new Float64Array(M+1);
const sa=new Int8Array(M*m),sb=new Int8Array(M*m);
function look(n){ // positions n..n+m-1: forced values by saturated classes must agree
 for(let j=0;j<m;j++){let p=0,q=0;const t=n+j;
  for(let d=j+1;d<=m;d++){const c=off[d-1]+t%d;if(a[c]+b[c]===h[d-1]){if(b[c]===0)p=1;else if(a[c]===0)q=1}}
  if(p&&q)return j}
 return m}
let maxReach=0,seq=[],bestseq='';
function rec(n){cnt[n]++;nodes++;if(n>best){best=n;bestseq=seq.join('')}
 if((nodes&0xfffff)===0&&Date.now()-t0>lim)throw 'time';
 if(n>=M)throw 'long';
 // lookahead: conflict at n+j means length <= n+j ; prune only if that cannot beat best
 
 for(const s of (n===0?[1]:[1,-1])){let ok=true;
  for(let d=1;d<=m;d++){const c=off[d-1]+n%d,i=n*m+d-1;sa[i]=a[c];sb[i]=b[c];
   if(s>0){a[c]++;if(b[c])b[c]--}else{b[c]++;if(a[c])a[c]--}
   if(a[c]+b[c]>h[d-1])ok=false}
  if(ok){seq.push(s>0?'+':'-');rec(n+1);seq.pop()}
  for(let d=1;d<=m;d++){const c=off[d-1]+n%d,i=n*m+d-1;a[c]=sa[i];b[c]=sb[i]}}
}
let st='EXHAUSTED';try{rec(0)}catch(e){st=String(e)}
console.log(h.join(','),st,'longest',best,'nodes',nodes,(Date.now()-t0)/1000+'s',bestseq);

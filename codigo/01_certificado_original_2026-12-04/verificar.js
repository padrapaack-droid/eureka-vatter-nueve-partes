function denseRanks(w) {
  const sums = [new Float64Array([0, 1])];
  for (let i = 0, N = 0; i < w.length; i++) {
    N += w[i];
    const f = new Float64Array(N + 1);
    f[0] = 1;
    let low = 1;
    for (let p = i; p >= 0; p--) {
      const high = w[p];
      if (low > high) continue;
      const prefix = sums[p];
      for (let j = low; j <= N; j++) {
        const hi = Math.min(j - low + 1, prefix.length - 1);
        const lo = Math.min(Math.max(0, j - high), prefix.length - 1);
        f[j] += prefix[hi] - prefix[lo];
      }
      low = high + 1;
    }
    const prefix = new Float64Array(N + 2);
    for (let j = 0; j <= N; j++) prefix[j + 1] = prefix[j] + f[j];
    sums.push(prefix);
  }
  const last = sums.at(-1), ranks = [];
  for (let j = 1; j < last.length; j++) ranks.push(last[j] - last[j - 1]);
  return ranks;
}
function centralDiffsDense(w) {
  const f = denseRanks(w), N = f.length - 1, d = [];
  for (let j = Math.ceil(N / 2) + 1; j <= Math.floor((N + w.length) / 2); j++) d.push(f[j] - f[j - 1]);
  return d;
}
// Exponents are encoded by 16*mask(high slots)+constant; constants <= 9.
const templates=new Map();
const least=Array.from({length:32},(_,i)=>i&-i);
const idx=Array.from({length:32},(_,i)=>31-Math.clz32(least[i]));
const C3=Array.from({length:800},(_,i)=>i*(i+1)*(i+2)/6); // used as C(z+3,3) at z+1
function cmp(a,b){return a<b?0:a>b?2:1;}
function templ(w){
  let key=0;for(let i=0;i<9;i+=2)for(let j=i+2;j<9;j+=2)key=3*key+cmp(w[i],w[j]);
  const cached=templates.get(key);if(cached)return cached;
  const N=9, T=Array.from({length:N+1},()=>new Map()), M=new Int8Array(N+1);T[N].set(0,1);
  function put(out,e,c){out.set(e,(out.get(e)??0)+c);}
  function trans(out,src,off,k,sign){
    let c=sign;for(let j=0;j<=k;j++){for(const [e,v] of src)put(out,e+off+j,c*v);if(j<k)c=-c*(k-j)/(j+1);}
  }
  for(let i=8;i>=0;i--){
    M[i]=M[i+1]+(i%2===0?1:0);
    trans(T[i],T[N],0,M[i],1);let prev=-1;
    for(let j=i;j<9;j++)if(prev<0||w[j]>w[prev]){
      const power=M[i]-M[j+1];
      if(j%2)trans(T[i],T[j+1],1,power,1);
      else{
        const L=(prev<0?0:prev%2?1:(16<<(prev/2)))+1,X=(16<<(j/2))+1;
        trans(T[i],T[j+1],L,power-1,1);
        trans(T[i],T[j+1],X,power-1,-1);
      }
      prev=j;
    }
  }
  const slots=Array.from({length:32},()=>[]);
  for(const [e,c] of T[0])if(c)slots[e>>4].push(e&15,c);
  const out=[];
  for(let m=0;m<32;m++){
    const slot=slots[m];if(!slot.length)continue;
    const values=new Float64Array(410);
    for(let i=0;i<slot.length;i+=2){
      const offset=slot[i]+3, coeff=slot[i+1];
      for(let j=offset;j<values.length;j++)values[j]+=coeff*C3[j-offset+1];
    }
    out.push(m,values);
  }
  templates.set(key,out);return out;
}
function alternating(highs) {
  return [highs[0], 1, highs[1], 1, highs[2], 1, highs[3], 1, highs[4]];
}


function negativeRange(d,s){
  if(s>0)return [0,Math.floor((-d-1)/s)];
  if(s<0)return [Math.max(0,Math.ceil((d+1)/(-s))),Infinity];
  return d<0?[0,Infinity]:[1,0];
}
const layouts=new Map(), nx=new Int32Array(32), ds=new Float64Array(4), emptySlope=[0,0,0,0];
function getLayouts(eq){
  const found=layouts.get(eq);if(found)return found;
  const rank=[2];for(let i=1;i<5;i++)rank.push(rank[i-1]+Number(!(eq&(1<<(i-1)))));
  const ans=[], w=[0,1,0,1,0,1,0,1,0], p=[0,0,0,0,0];
  function rec(mask,i){
    if(i===5){
      if(w[0]>w[8]||(w[0]===w[8]&&w[2]>w[6]))return;
      const t=templ(w), mapped=[];
      for(let j=0;j<t.length;j+=2){
        let s=0;for(let h=0;h<5;h++)if(t[j]&(1<<h))s|=1<<p[h];
        mapped.push(s,t[j+1]);
      }
      ans.push({p:p.slice(),terms:mapped,minpos:p.indexOf(0)*2});return;
    }
    let previous=-1;
    for(let j=0;j<5;j++)if(!(mask&(1<<j))&&rank[j]!==previous){
      previous=rank[j];p[i]=j;w[2*i]=rank[j];rec(mask|(1<<j),i+1);
    }
  }
  rec(0,0);layouts.set(eq,ans);return ans;
}
function evaluateLayout(t,J){
  let a=0,b=0,c=0,d=0;
  for(let i=0;i<t.length;i+=2){
    const z=J-nx[t[i]];
    if(z>=-3){
      const T=t[i+1];
      if(z>=0)a+=T[z+3];
      if(z>=-1)b+=T[z+4];
      if(z>=-2)c+=T[z+5];
      d+=T[z+6];
    }
  }
  ds[0]=a;ds[1]=b;ds[2]=c;ds[3]=d;
}
function verifyFast(u){
  const count={u,lowDeficit:0,affineRays:0,tiedMinimum:0,differences:0,slopeChecks:0,denseChecks:0};
  const W=[0,1,0,1,0,1,0,1,0], S=u+4, K=2*S+2*u+9, basis=[];
  for(let p=0;p<9;p+=2)for(let parity=0;parity<2;parity++){
    const sample=alternating(Array.from({length:5},(_,i)=>2*i===p?u:u+6));
    if(parity!==u%2)sample[p===0?2:0]++;
    const d0=centralDiffsDense(sample),d1=centralDiffsDense(sample.map(x=>x>u?x+1:x));
    const s=d1.map((v,i)=>v-d0[i]);
    if(s.some((x,j)=>j>0&&x>=s[j-1]))throw Error("bad curvature slope");
    basis[p*2+parity]=s;
  }
  function check(sorted,branch){
    let eq=0;
    for(let i=1;i<5;i++)if(sorted[i]===sorted[i-1])eq|=1<<(i-1);
    const visits=getLayouts(eq);
    for(let m=1;m<32;m++)nx[m]=nx[m^least[m]]+sorted[idx[m]];
    const N=nx[31]+4, J=Math.ceil(N/2)+1;
    const ray=branch==="affineRays";
    for(const entry of visits){
      evaluateLayout(entry.terms,J);
      const slope=ray?basis[entry.minpos*2+(N&1)]:emptySlope;
      if((count[branch]&4095)===0){
        for(let l=0;l<5;l++)W[2*l]=sorted[entry.p[l]];
        const d0=centralDiffsDense(W);
        if(d0.some((x,i)=>x!==ds[i]))throw Error(JSON.stringify({msg:"dense mismatch",W,d0,ds:[...ds]}));
        count.denseChecks++;
        if(ray){
          const d1=centralDiffsDense(W.map(x=>x>u?x+1:x));
          if(d1.some((x,i)=>x-d0[i]!==slope[i]))throw Error("slope mismatch");
          count.slopeChecks++;
        }
      }
      for(let j=0;j<4;j++)for(let h=j+1;h<4;h++){
        if(ds[j]>=ds[h])continue;
        if(!ray){
          if(ds[j]<0&&ds[h]>0)throw Error(JSON.stringify({msg:"static sign inversion",sorted,p:entry.p,ds:[...ds]}));
          continue;
        }
        const [l1,r1]=negativeRange(ds[j],slope[j]);
        const [l2,r2]=negativeRange(-ds[h],-slope[h]);
        if(Math.max(l1,l2)<=Math.min(r1,r2))
          throw Error(JSON.stringify({msg:"ray sign inversion",sorted,p:entry.p,ds:[...ds],slope,first:j,second:h,t:Math.max(l1,l2)}));
      }
      count[branch]++;
    }
  }
  for(let k=0;k<=K;k++){
    const T=Math.max(u+1,k+1),G=k-S;
    for(let D=u+1;D<=T;D++)for(let C=D;C<=T;C++)for(let B=C;B<=T;B++){
      const A=B+C+D-G;
      if(A>=B)check([u,D,C,B,A],k<2*S+6?"lowDeficit":"affineRays");
    }
  }
  const W2=2*u+4;
  for(let C=u;C<=u+2;C++)for(let d=0;d<=W2+C;d++){
    const cap=Math.max(C+1,Math.ceil((W2+C+7-d)/2));
    for(let B=C;B<=cap;B++)check([u,u,C,B,B+d],"tiedMinimum");
  }
  for(let k=0;k<=2*W2+7;k++)for(let C=Math.max(u+3,k-W2);C<=k+1;C++)for(let B=C;B<=k+1;B++)
    check([u,u,C,B,B+C+W2-k],"tiedMinimum");
  count.total=count.lowDeficit+count.affineRays+count.tiedMinimum;
  count.differences=4*(count.total+count.denseChecks+count.slopeChecks);
  return count;
}
const input=process.argv.slice(2).map(Number);
const selected=input.length?input:Array.from({length:11},(_,i)=>i+2);
for(const u of selected){
  if(!Number.isInteger(u)||u<2||u>12)throw Error("u must be an integer from 2 through 12");
  console.log(verifyFast(u));
}

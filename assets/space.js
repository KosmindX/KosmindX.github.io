// Real-time deep-space scene: lensed black hole, star flight and a Mars-like planet. No libraries.
{
const cv=document.getElementById('space'),gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'high-performance'});
const FS=`precision highp float;
uniform vec2 R;uniform float T,F;uniform vec4 B;uniform vec4 P;
float h1(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
vec2 h2(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
vec3 stars(vec2 u){vec3 c=vec3(0);for(int i=0;i<5;i++){float fi=float(i),d=fract(fi*.2+F);float sc=mix(26.,2.,d);vec2 g=u*sc+fi*17.3,id=floor(g);vec2 r=h2(id+fi*51.);
vec2 q=fract(g)-.5-(r-.5)*.7;float l=length(q)*R.y/sc,m=pow(r.x*r.y,3.);float s=exp(-l*l*.55/(.5+d*2.2))*(.25+2.6*m)+.12*m*exp(-l*.28);
c+=s*step(.45,r.y)*smoothstep(0.,.25,d)*smoothstep(1.,.8,d)*mix(vec3(1.,.78,.6),vec3(.68,.82,1.),r.x);}return c;}
vec3 sky(vec2 u){vec2 b=mat2(.82,-.57,.57,.82)*u;float n=fbm(vec3(b*2.6,F*.6)),n2=fbm(vec3(b*5.+n*2.,3.+F*.6));
float band=exp(-pow((b.y+.04+(n-.5)*.35)*3.2,2.));vec3 c=vec3(.0012,.002,.0055)+band*(vec3(.03,.055,.15)*n2*n+vec3(.13,.05,.06)*pow(n2,3.2));
c*=1.-.65*band*smoothstep(.5,.75,fbm(vec3(b*7.,9.)));return c+stars(u)*(1.+band*.6);}
vec3 disk(vec3 p,vec3 v,out float al){float r=length(p.xz);float a=atan(p.z,p.x)-T*.22;
float n=ns(vec3(r*5.,cos(a)*2.2,sin(a)*2.2))*.55+ns(vec3(r*13.,cos(a)*5.,sin(a)*5.))*.45;
float e=smoothstep(2.6,3.2,r)*smoothstep(9.5,5.,r);vec3 dir=normalize(vec3(-p.z,0.,p.x));float dop=pow(1.+.52*dot(dir,-normalize(v)),3.);
float t=clamp((r-2.6)/6.,0.,1.);vec3 c=mix(vec3(1.,.93,.82),mix(vec3(1.,.56,.2),vec3(.62,.13,.03),smoothstep(.3,1.,t)),smoothstep(0.,.35,t));
al=clamp(e*(.25+1.1*n),0.,.96);return c*e*(.25+1.9*n*n)*dop*(2.1-1.5*t);}
void main(){vec2 u=(gl_FragCoord.xy-.5*R)/R.y;vec3 col=vec3(0);float tr=1.;vec2 su=u;
if(B.w>.003){vec2 q=(u-B.xy)/B.z;float ql=length(q);if(ql<1.25){
float ti=.17,ro2=.36;q=mat2(cos(ro2),-sin(ro2),sin(ro2),cos(ro2))*q;vec3 p=vec3(0.,sin(ti),-cos(ti))*17.;vec3 f=-normalize(p),x=vec3(1,0,0),y=cross(f,x);vec3 v=normalize(f*1.75+x*q.x+y*q.y),v0=v;
vec3 h=cross(p,v);float hh=dot(h,h);bool dead=false;
for(int i=0;i<110;i++){float r=length(p);if(r<1.02){dead=true;break;}if(r>19.&&dot(p,v)>0.)break;float dt=clamp(r*.11,.05,1.1);vec3 o=p;v+=-1.5*hh*p/pow(r,5.)*dt;p+=v*dt;
if(o.y*p.y<0.){vec3 c=mix(o,p,o.y/(o.y-p.y));float r2=length(c.xz);if(r2>2.6&&r2<9.5){float al;vec3 e=disk(c,v,al);col+=tr*e;tr*=1.-al;}}}
float w=smoothstep(1.25,.75,ql);if(dead)tr=0.;else{v=normalize(v);vec2 a=vec2(dot(v,x),dot(v,y))/max(dot(v,f),.15),a0=vec2(dot(v0,x),dot(v0,y))/dot(v0,f);vec2 dl=(a-a0)*w;dl=mat2(cos(ro2),sin(ro2),-sin(ro2),cos(ro2))*dl;su=u+dl*B.z*1.2;}
col*=B.w;tr=mix(1.,tr,B.w);}
col+=tr*vec3(1.,.5,.2)*.022*B.w*exp(-ql*2.6);}
if(tr>.004)col+=tr*sky(su);
if(P.w>.003){vec2 q=(u-P.xy)/P.z;float l=length(q);vec3 L=normalize(vec3(-.72,.5,.3));
if(l<1.){vec3 n=vec3(q,sqrt(1.-l*l));float a=T*.012;vec3 s=n;s.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*s.xz;
float w=fbm(s*2.2+4.),k=fbm(s*5.+w*2.6),d=fbm(s*26.+k*2.);vec3 e=vec3(.05,0,0);float dx=fbm((s+e.xyy)*9.)-fbm((s-e.xyy)*9.),dy=fbm((s+e.yxy)*9.)-fbm((s-e.yxy)*9.);
vec3 nn=normalize(n-vec3(dx,dy,0.)*.75);vec3 al=mix(vec3(.24,.09,.05),vec3(.78,.36,.17),smoothstep(.3,.66,k));al=mix(al,vec3(.93,.62,.4),smoothstep(.52,.75,w)*.6)*(.2+1.5*d);
al=mix(al,vec3(.9,.9,.92),smoothstep(.9,.95,s.y+(d-.5)*.12));float df=max(dot(nn,L),0.)*smoothstep(-.08,.25,dot(n,L));float rim=pow(1.-n.z,3.);
vec3 pc=al*df*1.55+vec3(.42,.6,.95)*rim*smoothstep(-.25,.6,dot(n,L))*.75;col=mix(col,pc,P.w*smoothstep(1.,1.-2.5/(P.z*R.y),l));}
else{float g=exp(-(l-1.)*26.)*smoothstep(-.35,.7,dot(q/l,L.xy));col+=vec3(.36,.55,.95)*g*.6*P.w;}}
col=col*(1.+col*.18)/(1.+col*.72);col=pow(col,vec3(.4545*1.12));col+=(h1(vec3(gl_FragCoord.xy,T))-.5)/160.;gl_FragColor=vec4(col,1.);}`;
const still=matchMedia('(prefers-reduced-motion:reduce)');
const start=()=>{
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'),2,gl.FLOAT,false,0,0);
 const U=n=>gl.getUniformLocation(pr,n),uR=U('R'),uT=U('T'),uF=U('F'),uB=U('B'),uP=U('P');
 const end=document.getElementById('contact');let q=1,y=scrollY,last=0,slow=0,fast=0,dirty=true,shown=0;
 const size=()=>{const w=innerWidth,h=innerHeight,s=Math.min(devicePixelRatio||1,1.5,Math.sqrt(1.5e6/(w*h)))*q;cv.width=Math.max(2,w*s|0);cv.height=Math.max(2,h*s|0);gl.viewport(0,0,cv.width,cv.height);dirty=true};
 const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
 const draw=t=>{const vh=innerHeight,as=innerWidth/vh,wide=as>1,p=y/vh,b=(y+vh-end.offsetTop)/vh;
  gl.uniform2f(uR,cv.width,cv.height);gl.uniform1f(uT,still.matches?8:t);gl.uniform1f(uF,p*.16+(still.matches?0:t*.0016));
  const k=ss(0,1.5,p),bs=(wide?Math.min(.7,as*.42):as*.95)*(1-.62*k);
  gl.uniform4f(uB,wide?as*.235+k*as*.12:.03,(wide?.0:-.2)+p*.42,bs,1-ss(1.1,1.9,p));
  const e=ss(.25,1.05,b);gl.uniform4f(uP,wide?as*.3*(1-e):.1*(1-e),-1.65+e*.72,(wide?.72:.6)+e*.12,ss(0,.35,b));
  gl.drawArrays(gl.TRIANGLES,0,3)};
 const loop=n=>{requestAnimationFrame(loop);if(document.hidden)return;const dt=n-last;if(dt<30)return;last=n;const ty=scrollY,mv=Math.abs(ty-y)>.4;y=still.matches?ty:y+(ty-y)*(1-Math.exp(-dt/170));
  if(still.matches&&!dirty&&!mv)return;dirty=false;draw(n/1000);if(!shown){shown=1;setTimeout(()=>{gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));cv.classList.add('on')},900)}
  if(dt<400){if(dt>58){if(++slow>14&&q>.36){q*=.78;slow=0;size();draw(n/1000)}}else slow=Math.max(0,slow-1)}};
 size();addEventListener('resize',()=>{size();draw(last/1000)});still.addEventListener('change',()=>dirty=true);cv.addEventListener('webglcontextlost',()=>cv.hidden=true);requestAnimationFrame(loop)};
if(gl)try{start()}catch(e){cv.hidden=true;console.warn('Space scene unavailable:',e.message)}else cv.hidden=true;
}

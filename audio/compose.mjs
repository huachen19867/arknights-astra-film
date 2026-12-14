import fs from 'node:fs'
import {SR,st,mk,rng,addS,pan,peak,norm,bqc,filt,writeWav24,mtof,TAU} from '../../.references/noroi-iwai/audio/inst_core.mjs'
import {kick,snare,cym,tom,brushTap,brushSweep} from '../../.references/noroi-iwai/audio/inst_drums.mjs'
import {solo} from '../../.references/noroi-iwai/audio/inst_bow.mjs'
import {choir,pianoNote} from '../../.references/noroi-iwai/audio/inst_keys.mjs'
import {kotoDI,guitarDI,amp} from '../../.references/noroi-iwai/audio/inst_pluck.mjs'
import {sound} from './sound.mjs'
const clock=JSON.parse(fs.readFileSync('out/timing.json'))
const N=SR*240,beat=60/144,bar=beat*4,R=rng('the-long-road'),music=st(N),fx=st(N)
const wav=new Float32Array(65536)
for(let i=0;i<wav.length;i++)wav[i]=Math.sin(TAU*i/65536)
const sin=x=>wav[(x*65536)&65535]
function put(dst,x,t,g,p=0){
 const at=Math.round(t*SR),v=x.L?Math.max(peak(x.L),peak(x.R)):peak(x)
 if(!Number.isFinite(v)||!v)throw Error('silent voice '+t)
 if(x.L)addS(dst,x,g/v,at);else pan(dst,x,p,g/v,at)
}
function note(dst,t,hz,dur,g,p,kind='bell',end=hz){
 const n=Math.floor(dur*SR),buf=mk(n)
 let phase=0
 const slow=['string','reed','brass','pad'].includes(kind),pl=kind==='bell',hit=kind==='hit'
 const a=slow?Math.min(.23,dur*.22):.003
 for(let i=0;i<n;i++){
  const s=i/SR,q=s/dur
  phase+=(hz+(end-hz)*(hit?1-Math.exp(-q*10):q))*(1+(slow?.003*sin(s*5.2):0))/SR
  let y=sin(phase),env=Math.min(1,s/a,(dur-s)/Math.min(.21,dur*.31))
  if(pl){env*=Math.exp(-4*q);y+=.32*sin(phase*2.007)+.18*sin(phase*4.11)*Math.exp(-9*q)}
  if(kind==='pad'||kind==='string')y=.46*y+.32*sin(phase*1.004)+.27*sin(phase*.997)+.19*sin(phase*2.002)+.084*sin(phase*3)+.052*sin(phase*4)
  if(kind==='reed')y+=.25*sin(phase*2+.01*sin(phase*5))+.1*sin(phase*3)
  if(kind==='brass')y=Math.tanh(1.3*y+.63*sin(2*phase)+.49*sin(3*phase)+.32*sin(4*phase)+.21*sin(5*phase))
  if(kind==='bass')y=.76*y+.23*sin(phase*2)+.13*sin(phase*3)+.095*sin(phase*4)+.07*sin(phase*5)
  if(hit)env*=Math.exp(-5*q)
  buf[i]=y*env
 }
 pan(dst,buf,p,g,Math.round(t*SR))
}
function hiss(dst,t,dur,lo,hi,g,p=0,shape=0){
 const buf=mk(Math.floor(SR*dur))
 for(let i=0;i<buf.length;i++)buf[i]=R.u()*2-1
 filt(buf,bqc.hp(lo),bqc.lp(hi))
 norm(buf,g)
 for(let i=0;i<buf.length;i++){
   const q=i/buf.length
   buf[i]*=shape>0?Math.pow(q,shape)*(1-q**32):shape<0?Math.min(1,q*150)*Math.exp(shape*q)*(1-q):Math.sin(Math.PI*q)**.6
 }
 pan(dst,buf,p,1,Math.round(t*SR))
}
const chords={
 Dm:[38,50,57,62,65],Bb9:[34,53,58,60,62],As:[33,52,55,57,62],Bb:[34,53,58,62,65],C:[36,52,55,60,64],Gm:[31,50,55,58,62],A7:[33,52,55,57,61],CE:[40,52,55,60,64],F:[29,53,57,60,65],
 Cm:[36,51,55,60,63],Ab:[32,51,56,60,63],Fm7:[29,51,56,60,65],G7:[31,53,55,59,62],Cm9:[36,51,58,62,67],Eb:[39,51,55,58,63],Ab7:[32,55,56,60,63],Gs:[31,50,55,60,62],D7:[38,54,57,60,62],D5:[38,50,57,62,69],G9:[31,50,55,59,69],Bs:[35,50,57,59,66],
 F7:[29,53,57,60,64],Dm9:[38,53,57,60,64],Bb7:[34,53,57,58,62],G:[31,50,55,59,62],A:[33,52,57,61,64],Em:[40,52,55,59,64],D:[38,50,54,57,62],B7:[35,51,57,59,66],D9:[38,54,57,62,64],AC:[37,52,57,61,64],Gmaj:[31,50,54,59,62],Ds:[38,50,57,62,64]}
const seq=[]
function until(end,str){const p=str.split(' ');let i=0;while(seq.length<end)seq.push(p[i++%p.length])}
until(16,'Dm Dm Bb9 As');until(32,'Dm Bb C Dm Gm Bb C A7');until(44,'Dm CE Bb A7');until(52,'Dm Bb F C')
until(60,'Cm Ab Fm7 G7');until(72,'Cm9 Eb Ab7 Gs');until(78,'Gm Eb Cm D7');until(92,'D5 G9 As Bs');until(102,'F7 CE Dm9 Bb7');until(108,'G G A A G A')
until(116,'Dm Eb Dm A7');until(132,'Em C G D Em C D B7');until(142,'D9 AC Bs Gmaj Ds');until(144,'Ds')
const cello=[],zither=[],voices=[],rock=[],score=[]
const theme=[[74,81,77,76],[74,69,72,74],[77,74,72,69],[76,74,69,73]]
const rise=[[76,79,83,88],[86,84,83,79],[83,86,91,90],[86,81,78,76],[76,83,86,88],[91,88,84,83],[90,86,81,78],[87,83,78,75]]
for(let b=0;b<144;b++){
 const t=b*bar,[root,...c]=chords[seq[b]],drive=(b>=16&&b<32)||(b>=44&&b<52)||(b>=98&&b<132)
 const loud=b>=116&&b<132,epic=loud||(b>=44&&b<52),at=q=>t+beat*q
 const play=(q,m,d,v,p,kind)=>note(music,at(q),mtof(m),beat*d,v,p,kind)
 const ev=(q,n,d,v)=>({t:at(q),n,dur:beat*d,v})
 let line=[]
 if(b<132){
    const weight=b<8?.032:b<16?.049:epic?.086:b>=60&&b<72?.073:.061
    c.forEach((m,j)=>play(j*.042,m,4.38,weight*(1-j*.085),[-.55,.46,-.19,.6][j],'pad'))
    if(!drive)play(0,root,3.91,weight*1.48,0,'bass')
 }
 if(b<16){
    note(music,t,59,.78,.14,0,'hit',39)
    if(b>=8)note(music,at(2.5),58,.43,.08,0,'hit',39)
    cello.push(ev(.12,[50,45,46,40,50,53,46,45][b%8],3.78,.58))
    if(b>=7){line=theme[b%4];[0,1.5,2.5,3].forEach((q,j)=>play(q,line[j],4-j*.4,.064-j*.009,j*.2-.38,'bell'))}
 }
 if(drive){
    const beats=loud?[0,.5,1,1.75,2,2.5,3,3.5]:b<32?[0,1.5,2.5]:[0,1.5,2,3.5]
    beats.forEach((q,j)=>put(music,kick(.9,j%2),at(q),j?.217:.33))
    for(const q of (b>=108&&b<116?[2]:[1,3]))put(music,snare(.83,b%2),at(q),.207,.07)
    for(let j=0;j<8;j++){
      put(music,cym(j===7&&b%2?'hato':'hatc',.65,j%3),at(j/2),j%2?.055:.078,.34)
      play(j/2,root+(j===5||j===7?12:0),.46,.126,0,'bass')
    }
    if(b%4===0)put(music,cym('crashA',.93,1),t,.145)
    if(b%4===3)for(let j=0;j<3;j++)put(music,tom(.86,j,148-j*28),at(3.25+j*.25),.154,.44-j*.4)
    if(b<32||epic){
      for(let j=0;j<(loud?16:8);j++)play(j/(loud?4:2),c[[0,2,1,3,2,1,0,1][j%8]]+(j%4===3?12:0),loud?.226:.38,.098,j%2?.48:-.48,'string')
      line=loud?rise[b%8]:theme[b%4]
      const rhythm=[0,1.5,2,3]
      rhythm.forEach((q,j)=>play(q,line[j]-12,[1.55,.51,1,1.04][j],epic?.132:.08,-.15,epic?'brass':'string'))
    }
    if(epic||b>=98&&b<108)for(const q of [0,1.5,2.5])rock.push(ev(q,root+12,q? .91:1.41,.83))
 }
 if(b>=32&&b<44){
   for(const q of [0,2])hiss(music,at(q),.065,1500,6300,.1,q?-.38:.38,-6)
   cello.push(ev(0,c[2]-12,3.85,.62))
   if(b>=38)play(0,c[3]+12,4.16,.011*(b-37),.3,'string')
 }
 if(b>=52&&b<60){
   for(let j=0;j<4;j++){
      play(j,[root,root+7,c[1]-12,chords[seq[b+1]][0]+1][j],.88,.132,0,'bass')
      put(music,brushTap(.71,j),at(j+.63),.126,.28)
      if(j%2)put(music,brushSweep(.39,.75,j),at(j),.115,-.35)
   }
   for(const q of [.63,2,2.63,3.63])rock.push(ev(q,c[q===2?3:1],.41,.52))
 }
 if(b>=60&&b<72||loud){
    line=b<72?[72,70,67,65,63,67,72,74,75,77,75,74]:[76,79,83,81,79,76,78,75]
    voices.push(ev(.02,line[(b-60)%line.length]-12,4.06,.71),ev(.07,c[2],4,.5))
 }
 if(b>=72&&b<78){
    line=[[55,62,65,67],[63,62,58,55],[60,63,67,72],[69,66,62,57],[58,62,67,69],[70,67,62,57]][b-72]
    ;[0,1.5,2,3].forEach((q,j)=>cello.push({...ev(q,line[j],[1.5,.5,1,1][j],.83),slur:j>0}))
 }
 if(b>=78&&b<92){
    line=[[74,76,81,83],[86,83,81,76],[78,81,76,74],[71,74,76,78],[81,86,88,86],[83,81,78,76],[74,71,69,64]][(b-78)%7]
    ;[0,1.5,2,3].forEach((q,j)=>play(q,line[j],[1.41,.49,.91,.93][j],.09-.012*j,.19,'reed'))
    for(const j of [0,2,3,5,6])zither.push(ev(j*.5,c[[0,1,2,3][j%4]],2.4,.65))
 }
 if(b>=92&&b<108){
    for(let j=0;j<8;j++){
      const m=c[[0,2,1,3,0,2,3,1][j]]+(j>3?12:0)
      play(j*.5,m,1.9,.074,.48*Math.sin(j),'bell')
      play(j*.5+.75,m,1.7,.024,-.48*Math.sin(j),'bell')
    }
    if(b>=98)play(0,c[3],4.12,(b-96)*.011,.23,'brass')
 }
 if(b>=132&&b<143){
   const notes=[root+12,c[1],c[2],c[3],c[2]+12,c[1]+12]
   if(b>=140)notes.splice(3)
   notes.forEach((m,i)=>put(music,pianoNote(m,.42,2.5,{felt:1,seed:i}),at(i*.5+(b===132?1:0)),(.108-.009*i)*Math.min(1,(144-b)/4)))
   if(b>=133)cello.push(ev(.1,root+12,3.84,.34))
 }
 score.push({bar:b,startFrame:b*40,chord:seq[b],line})
}
fs.writeFileSync('audio/score.json',JSON.stringify(score,null,2))
console.log('Rendering solos')
function layer(events,fn,g,p=0){
 const offset=Math.max(0,events[0].t-.14),n=Math.ceil((events.at(-1).t-offset+3)*SR)
 const x=fn(events.map(e=>({...e,t:e.t-offset})),n)
 put(music,x,offset,g,p)
}
for(const b of [0,32,72,132])layer(cello.filter(e=>e.t>=b*bar&&e.t<(b+16)*bar),(a,n)=>solo(a,{n,seed:b,body:'cello',vd:27}),b===72?.213:b===132?.058:.12,-.25)
layer(zither,(a,n)=>kotoDI(a,19,{n}),.16,-.31)
for(const b of [60,116])layer(voices.filter(e=>e.t>=b*bar&&e.t<(b+16)*bar),(a,n)=>choir(a,{n,players:4}),.133)
for(const b of [44,52,98,116]){
 const a=rock.filter(e=>e.t>=b*bar&&e.t<(b+(b===116?16:b===98?10:8))*bar)
 for(const s of [-1,1])layer(a,(events,n)=>amp(guitarDI(events.map(e=>({...e,n:[e.n+(s===1?7:0)]})),b+s,{n}),{type:b===52?'clean':'hi',drive:b===52?.33:1.36}),b===52?.065:.115,s*.67)
}
sound({events:clock.events,fx,note,hiss,R})
function room(bus,level){
 for(const [seconds,mix] of [[.071,.54],[.117,.52],[.179,.49],[.269,.37]]){
  const d=Math.round(seconds*SR)
  let l=0,r=0
  for(let i=d;i<N;i++){
    l+=.29*(bus.R[i-d]-l);r+=.28*(bus.L[i-d]-r)
    bus.L[i]+=level*mix*l;bus.R[i]+=level*mix*r
  }
 }
}
room(music,.26);room(fx,.32)
for(const x of [fx.L,fx.R,music.L,music.R])if(peak(x)>1)throw Error('overload '+peak(x))
const master=st(N)
for(let i=0;i<N;i++){
 const f=i/2000
 const env=Math.min(1,Math.max(0,(1758-f)/4)+(f>=1760?1:0),Math.max(0,(5760-f)/24))
 const tail=f<5280?Math.min(1,(5280-f)/4):Math.min(1,(f-5280)/12)
 for(const k of ['L','R']){
   const x=(music[k][i]*tail+fx[k][i])*env
   if(!Number.isFinite(x))throw Error('nonfinite '+i)
   master[k][i]=.865*Math.tanh(1.64*x)
 }
}
writeWav24('out/audio/music.wav',music)
writeWav24('out/audio/effects.wav',fx)
writeWav24('out/audio/master.wav',master)
console.log('240 s',peak(master.L),peak(master.R))



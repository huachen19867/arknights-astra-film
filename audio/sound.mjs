export function sound({events,fx,note,hiss,R}){
 const air=(t,d,l,h,g,p=0,e=0)=>hiss(fx,t,d,l,h,g,p,e)
 const tone=(t,f,d,v,p=0,k='bell',end=f)=>note(fx,t,f,d,v,p,k,end)
 const blow=(t,v)=>{tone(t,153,1.74,v,0,'hit',32);air(t,1.26,65,421,v*.87,0,-5)}
 const glass=(t,n,base)=>{for(let i=0;i<n;i++)tone(t+R.u()**2*1.6,base*R.r(1,5),R.r(.13,1.14),R.r(.006,.027),R.r(-.97,.97))}
 air(26,28,680,6800,.083,-.3);air(51,19,320,2220,.127,.2)
 air(64,9.22,150,6100,.18,0,2)
 air(86,17,790,7800,.112,.17)
 air(165,6.66,730,4900,.17,-.1,2)
 air(184,13,43,275,.25)
 air(221,19,165,1670,.068)
 for(const {frame,id} of events){
  const t=frame/24
  switch(id){
   case 'env_ash_wind':
    air(t,18,68,760,.18,-.31);air(t,21,206,1270,.09,.4)
    for(const s of [1,6,11])tone(s,218,3,.033,-.32,'string',277)
    break
   case 'babel_chime':for(const f of [587.33,880,1174.66,1762])tone(t,f,5,.055);break
   case 'chixiao_draw':air(t,1.45,2200,12100,.26,.48,-6);tone(t,1120,.53,.085,-.23,'bell',2320);break
   case 'manga_triple_slash':air(t,.25,500,8900,.39,(frame-1140)/27,-4);blow(t,.22);break
   case 'letter_opener':air(t,.48,2710,8750,.27,.32,-3);tone(t,1861,.28,.048);break
   case 'paper_fold_freeze':for(const s of [0,.11,.23])air(t+s,.25,880,6010,.29,-.2,-4);break
   case 'unshone_glory_drop':blow(t,.5);tone(t,96,2.3,.24,0,'hit',27);air(t,2.58,315,5400,.31,0,-3);break
   case 'radiant_spear_hit':blow(t,.33);glass(t,16,630);break
   case 'texas_sword_rain':for(let j=0;j<15;j++){const s=t+j*.067;air(s,.17,2100,9500,.22,R.r(-1,1),-4);tone(s,1101+j*83,.27,.042)}break
   case 'abyss_submerge':air(t,4.1,40,445,.32);tone(t,93,4.1,.12,0,'pad',41);break
   case 'cello_bow_draw':air(t,.52,550,3840,.11,-.29,-3);break
   case 'rice_field_breeze':air(t,6,1480,7050,.068,-.48);for(let j=0;j<6;j++)tone(t+.33*j,[880,1175,1480][j%3],1.36,.034,.42);break
   case 'sky_dome_shatter':blow(t,.38);air(t,2.21,1420,10200,.31,0,-3);glass(t,117,804);break
   case 'mon3tr_crystal':glass(t,30,369);tone(t,440,.58,.043,0,'bell',1700);break
   case 'logos_brush_spell':tone(t,380,.28,.14,0,'hit',1270);glass(t,17,458);break
   case 'wisadel_cannon':tone(t,115,.42,.13,0,'reed',727);for(const s of [.42,.7,.87])blow(t+s,.31);break
   case 'dawn_water_drop':tone(t,530,.32,.155,0,'hit',1460);tone(t+.057,1210,.36,.048,.28,'hit',2010);air(t,.23,750,9300,.09,0,-6);break
   default:throw Error('unscored event '+id)
  }
 }
}

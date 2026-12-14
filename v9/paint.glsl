// Palette groups live on the actual skinned surface. Keep the coarse highlight
// fixed to the skull, not the normal of each small ribbon.
float rh(vec2 p){
    vec3 q=fract(p.xyx*vec3(.1297,.119,.1031));
    q+=dot(q,q.yzx+31.17);
    return fract((q.x+q.y)*q.z);
}
float stipple(vec2 xy){
    vec2 g=floor(xy),f=fract(xy);
    f=f*f*(3.-2.*f);
    return mix(mix(rh(g),rh(g+vec2(1,0)),f.x),mix(rh(g+vec2(0,1)),rh(g+1.),f.x),f.y);
}
uniform mat3 skull;
// Lighting in character space: place the great masses first, then add broken
// painted edges and highlights. The screen light only changes their value.
vec3 locks(vec3 base, vec3 normal,float shadow){
    bool noon=style==0||style==5||style==8||style==9;
    bool veteran=style==4;
    float luminosity=dot(base,vec3(.27,.61,.12));
    float u=uv.x,v=uv.y;
    vec3 form=normalize(skull*vec3(P.x,clamp(P.y+21.,-280.,210.),P.z+33.));
    vec3 gn=normalize(.84*form+.16*normal);
    float key=dot(gn,normalize(vec3(-.68,-.73,.27)));
    float taper=smoothstep(.57,.95,v);
    vec2 grain=vec2(u+.066*sin(5.*v+.32*seed),v)*vec2(14.,2.56)+seed*5.63;
    float dry=stipple(grain);
    float fleck=stipple(grain*vec2(3.7,4.1));
    float tooth=stipple(grain*vec2(8.3,6.8));
    float brush=.49*dry+.36*fleck+.15*tooth-.49;
    float under=smoothstep(-.38,-.33,key+.24*brush);
    float sheen=smoothstep(.34,.395,key+.23*brush);
    float age=smoothstep(48.,257.,P.y);
    float sun=clamp(.59+.41*key-.074*age,0.,1.);
    vec3 low=base*vec3(.49,.51,.565);
    vec3 mid=base*vec3(.821,.797,.786);
    vec3 hi=base*vec3(1.071,1.019,.933);
    if(style==0){
        low=vec3(.263,.226,.196);
        mid=base*vec3(.975,.961,.937);
        hi=base*vec3(1.23,1.17,1.05);
    }
    vec3 c=mix(low,mid,.54*under+.46*sun);
    c=mix(c,hi,.45*sheen+.38*sun);
    c+=base*brush*.116;
    float curve=dot(form,normalize(vec3(.16,-.98,.13)));
    float broken=abs(curve-.611+.079*brush+.028*sin(.041*P.x)-.024*cos(.062*P.x));
    float stripe=1.-smoothstep(.068,.094,broken+.04*brush);
    float soft=exp(-sq(6.1*broken));
    float fade=smoothstep(-.075,.47,form.z)*smoothstep(-.31,.63,key);
    vec3 shine=noon||veteran?vec3(1.,.812,.56):vec3(.72,.78,1.);
    c+=shine*(.192*stripe+.107*soft)*fade*(.46+.72*luminosity);
    c+=shine*.055*fade*(1.-smoothstep(.14,.17,broken))*smoothstep(.2,.46,brush);
    // Narrow split ribbons of shadow at each overlap, tapering at the end.
    float edge=type==14?abs(u):abs(sin(u*3.14159));
    float cut=smoothstep(.879,.979,edge+.062*brush);
    c*=1.-(.083+.16*luminosity)*cut*(1.-.52*taper);
    float lead=smoothstep(.65,.88,-form.x-.39*form.y+.21*brush);
    float sunset=smoothstep(.58,.74,-normal.x-.15*normal.y+.04*brush);
    c+=shine*lead*(.121+.35*age)*(.55+.45*sunset);
    c*=1.-shadow*vec3(.105,.119,.141);
    if(veteran)c+=vec3(.19,.147,.073)*smoothstep(.33,.73,form.y)*flash;
    if(style==0)c+=shine*.243*age*sunset;
    return c;
}
vec3 textile(vec3 base, vec3 normal, float key,float shadow) {
    vec2 fabric=vec2(uv.x*18.+seed,uv.y*7.);
    float f=stipple(fabric);
    float tooth=stipple(fabric*vec2(6.1,1.3));
    float pen=stipple(fabric*vec2(1.7,2.43));
    float local=key+.093*(f-.45)+.052*(pen-.35);
    float group=smoothstep(.15,.235,local);
    float hot=smoothstep(.62,.74,local);
    vec3 wash=mix(vec3(.62,.652,.729),vec3(.972,.966,.959),.33*group+.67*smoothstep(-.53,.84,local));
    vec3 c=base*wash;
    c+=vec3(.065,.059,.056)*hot+(.037+.037*group)*(f-.4)+.026*(tooth-.5);
    float worn=smoothstep(.74,.81,pen)*smoothstep(.47,.55,tooth);
    c+=vec3(.067,.064,.057)*worn;
    c-=vec3(.074,.066,.057)*smoothstep(.72,.85,f)*(1.-group*.66);
    c*=1.-.065*shadow;
    return c;
}

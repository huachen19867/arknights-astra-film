uniform sampler2D illustration,silhouette,expressions;
uniform float artTime;
uniform bool exact,hasPaper;
vec3 avgFace(float k,vec2 p){
    vec2 q=(p+vec2(0.,128.*(k-1.)))/vec2(128.,1408.);
    return textureLod(expressions,q,0.).bgr;
}
float bumpTime(float now,float at,float duration){
    float v=(now-at)/duration;
    return exp(-v*v);
}
void original(){
    float a=texture(silhouette,uv).r;
    if(a<.16)discard;
    vec2 xy=uv*2048.;
    float j=artTime;
    // Moving sleeves are geometry in the paper shot. The printed figure
    // retains the collar, shoulders, upper arms and every lock of hair.
    if(!exact&&hasPaper&&j<741.){
        if(xy.y>646.&&xy.y<1132.&&xy.x<904.-.061*(xy.y-649.)&&xy.x>692.)discard;
        if(xy.y>656.&&xy.y<1164.&&xy.x>1194.)discard;
    }
    if(shadows){col=vec4(1.);return;}
    vec3 c=texture(illustration,uv).bgr;
    if(exact){col=vec4(c,a);return;}
    if(xy.x>1002.&&xy.x<1105.&&xy.y>141.&&xy.y<246.){
        // The game ships eleven 128-square expression tiles. Register
        // eyelid and lip deltas separately onto the 2048 drawing.
        if(xy.y<201.){
            vec2 p=xy.x<1058.?(xy-vec2(925.4,52.25))/1.85:(xy-vec2(929.14,53.34))/1.82;
            float shut=max(max(bumpTime(j,225.,3.8),bumpTime(j,411.,4.6)),
                           max(bumpTime(j,593.,3.4),bumpTime(j,715.,3.9)));
            float down=1.-smoothstep(386.,402.,j);
            float side=smoothstep(621.,715.,j)*(1.-smoothstep(824.,887.,j));
            vec3 neutral=avgFace(1.,p);
            vec3 look=mix(neutral,avgFace(9.,p),max(.84*down,.79*side));
            look=mix(look,avgFace(6.,p),.84*smoothstep(811.,903.,j));
            vec3 current=mix(look,avgFace(3.,p),smoothstep(.08,.81,shut));
            float m=smoothstep(46.,49.,p.x)*(1.-smoothstep(88.,90.,p.x))*smoothstep(51.,55.,p.y)*(1.-smoothstep(73.,77.,p.y));
            c+=m*(current-neutral);
            c=mix(c,current,m*smoothstep(.37,.83,shut)*.67);
        }else{
            vec2 p=(xy-vec2(931.96,53.93))/1.77;
            vec3 neutral=avgFace(1.,p);
            float form=clamp(acting.x*1.38,0.,1.);
            float part=bumpTime(j,551.,6.);
            vec3 line=mix(neutral,avgFace(4.,p),form);
            line=mix(line,avgFace(10.,p),part);
            float m=smoothstep(51.,54.,p.x)*(1.-smoothstep(75.,80.,p.x))*smoothstep(87.,91.,p.y)*(1.-smoothstep(103.,107.,p.y));
            c+=m*(line-neutral);
            c=mix(c,line,m*.41*form);
        }
    }
    float rain=1.-smoothstep(892.,962.,j);
    float beat=bumpTime(j+.041*W.x,471.,39.);
    float light=(1.-rain)*smoothstep(-.41,.52,normalize(N).x-.31*normalize(N).y);
    float side=exp(-pow(abs((xy.x-943.+.04*xy.y)*.019),2.));
    c*=mix(vec3(1.03,.983,.936),vec3(.878,.898,.936),rain);
    c+=vec3(.068,.043,.016)*beat*(.5+.5*side)+vec3(.133,.084,.037)*light;
    c+=vec3(.028,.057,.091)*side*rain*(1.-.86*smoothstep(180.,470.,xy.y));
    col=vec4(c,smoothstep(.13,.88,a));
}
uniform vec3 artFace,artMood,phones;
uniform bool athletic;
uniform float song;
vec3 tile(vec2 p,float idx){
    return textureLod(expressions,vec2(p.x,(p.y+idx)*.2),0.).bgr;
}
void company(){
    float mat=texture(silhouette,uv).r;
    if(athletic){
        vec2 s=uv*vec2(textureSize(illustration,0));
        if(style==2){
            float center=591.-.065*(s.y-182.);
            if(s.y>598.||s.y>198.&&s.x<505.+39.*(1.-smoothstep(230.,302.,s.y))||s.y>262.&&s.x>center+100.-14.*smoothstep(251.,343.,s.y))discard;
        }
        if(style==3){
            if(s.y>832.||s.y>397.&&abs(s.x-693.)>123.+.12*(s.y-397.))discard;
        }
        if(style==6){
            float right=1164.+19.*(1.-smoothstep(167.,245.,s.y))+19.*smoothstep(263.,336.,s.y)+26.*smoothstep(353.,446.,s.y);
            if(s.y>932.||s.x>right||s.y>314.&&s.x<934.||s.x<894.)discard;
        }
    }
    if(style==8&&!exact&&artTime>40.){
        vec2 px=uv*1392.;
        float dx=abs(px.x-735.);
        // Keep the continuous collar and lapel. The instrument, arms and bow are separate solids.
        float edge=119.+34.*smoothstep(251.,339.,px.y);
        if(px.x>918.||dx>edge||px.y>774.)discard;
    }
    if(mat<.11||(!exact&&style==0&&mat<.43))discard;
    if(shadows){col=vec4(1.);return;}
    vec3 c=texture(illustration,uv).bgr;
    if(exact){col=vec4(c,mat);return;}
    vec2 p=(uv*vec2(textureSize(illustration,0))-artFace.xy)/artFace.z;
    if(min(p.x,p.y)>.0&&max(p.x,p.y)<1.){
        vec3 base=tile(p,0.);
        vec3 face=mix(tile(p,1.),tile(p,3.),artMood.y);
        face=mix(face,tile(p,4.),artMood.z);
        face=mix(face,tile(p,2.),artMood.x);
        float border=smoothstep(.01,.086,min(min(p.x,p.y),min(1.-p.x,1.-p.y)));
        float mask=border*smoothstep(.015,.14,length(face-base));
        if(style==3||style==11||style==10||style==12){
            float y=style==10?.541:style==12?.448:style==11?.539:.406;
            float m=1.-smoothstep(.092,.164,abs(p.y-y));
            mask=m*border*artMood.x;
            face=tile(p,2.);
            if(style==12){
                vec2 l=(p-vec2(.202,.359))/vec2(.194,.159);
                vec2 r=(p-vec2(.726,.505))/vec2(.186,.161);
                mask=(1.-smoothstep(.765,1.21,min(length(l),length(r))))*artMood.x;
                face=tile(clamp(p+vec2(.003,p.x<.46?.068:.097),vec2(.001),vec2(.999)),2.);
            }
            if(style>=10&&artTime>=88.){
                // Measured mouth centres and angles, in each original character's local UV.
                vec2 anchor=style==10?vec2(1021.,364.):style==11?vec2(734.,236.):vec2(846.,549.);
                vec2 d=uv*vec2(textureSize(illustration,0))-anchor;
                float slope=style==10?-.324:style==11?.14:.217;
                d.y-=d.x*slope;
                float a=phones.x;
                float lift=style==12?1.7:.0;
                float r=style==12?12.9:12.;
                float blendLine=style==12?1.:smoothstep(.008,.15,a);
                if(abs(d.x)<17.&&abs(d.y)<13.&&blendLine>.0){
                    vec3 skin=textureLod(illustration,uv+vec2(0.,-d.y-7.)/vec2(textureSize(illustration,0)),0.).bgr;
                    float cover=(1.-smoothstep(11.,16.,abs(d.x)))*(1.-smoothstep(4.6,7.6,abs(d.y)));
                    c=mix(c,skin,cover*blendLine);
                    vec2 lip=d/vec2(r*phones.y,.87+a*(style==10?8.2:6.8));
                    lip.y+=(lift*lip.x*lip.x-1.6*a)/(.87+6.8*a);
                    float edge=lip.x*lip.x+abs(lip.y);
                    vec3 inside=mix(vec3(.256,.072,.061),vec3(.926,.484,.396),smoothstep(-.01,.62,lip.y));
                    inside=mix(inside,vec3(.985,.89,.836),smoothstep(.78-phones.z,.91-phones.z,-lip.y)*smoothstep(.05,.29,a));
                    inside=mix(inside,vec3(.29,.122,.127),smoothstep(.61,.94,edge));
                    c=mix(c,inside,(1.-smoothstep(.81,1.2,edge))*blendLine);
                }
            }
        }
        if(style==8||style==10){
            mask*=1.-smoothstep(style==8?.47:.63,style==8?.58:.714,p.y);
        }
        if(style==5){
            // The 64px dialogue tile has its mouth 8 source pixels below the ink line.
            // Use only the eyelids. Keep the painted lip corners as articulation points.
            vec2 a=(p-vec2(.225,.459))/vec2(.163,.157);
            vec2 b=(p-vec2(.796,.364))/vec2(.214,.17);
            mask=artMood.x*(1.-smoothstep(.74,1.22,min(length(a),length(b))));
            face=tile(p,2.);
            vec2 d=uv*2048.-vec2(1230.,393.);
            d.y+=.104*d.x;
            float speak=smoothstep(.18,1.,artMood.z);
            float height=1.14+6.6*speak;
            vec2 lip=vec2(d.x/(12.8+.9*speak),(d.y-speak*1.3-.006*d.x*d.x)/height);
            float edge=abs(lip.y)+lip.x*lip.x;
            vec3 inside=mix(vec3(.39,.136,.11),vec3(.91,.503,.43),smoothstep(-.01,.57,lip.y));
            inside=mix(inside,vec3(1.,.891,.814),smoothstep(.26,.46,-lip.y)*speak);
            inside=mix(inside,vec3(.236,.084,.043),smoothstep(.81,.99,edge));
            c=mix(c,inside,smoothstep(.16,.42,artMood.z)*(1.-smoothstep(.811,1.15,edge)));
        }
        if(style==0){
            vec2 eye=(p-vec2(.29,.675))/vec2(.164,.101);
            vec2 eye2=(p-vec2(.651,.615))/vec2(.16,.095);
            vec2 lip=(p-vec2(.506,.831))/vec2(.119,.065);
            float open=1.-smoothstep(.74,1.12,length(eye));
            float close=1.-smoothstep(.75,1.12,length(eye2));
            float talk=1.-smoothstep(.78,1.14,length(lip));
            float wink=artTime>30.?bumpTime(artTime,106.,13.):0.;
            mask=border*max(max(open*(1.-wink),close*artMood.x),talk*(1.-wink));
            face=mix(face,base,smoothstep(.15,.93,wink));
            vec2 dx=vec2(1./128.,0.);
            vec3 low=.25*(tile(p+dx,1.)+tile(p-dx,1.)+tile(p+dx.yx,1.)+tile(p-dx.yx,1.));
            face+=clamp(.67*(tile(p,1.)-low),-.055,.055)*(1.-artMood.x);
        }
        c=mix(c,face,mask);
    }
    if(athletic){
        if(style==2&&song>.065){
            vec2 d=uv*1200.-vec2(589.,218.);
            d.y-=d.x*.13;
            float shape=pow(abs(d.x)/(7.36+1.34*song),2.)+abs(d.y-song*1.14)/(1.12+4.5*song);
            vec3 inside=mix(vec3(.274,.078,.109),vec3(.856,.434,.401),smoothstep(.2,3.19,d.y));
            inside=mix(inside,vec3(1.,.98,.911),smoothstep(1.14,1.96,-d.y));
            c=mix(c,inside,smoothstep(.062,.22,song)*(1.-smoothstep(.78,1.14,shape)));
        }
        c*=style==6?vec3(.784,.812,.937):vec3(.707,.766,.909);
        c+=accent*(flash*.108+.053*smoothstep(.53,.98,normalize(N).x));
    }
    if(style==7&&song>0.){
        vec2 d=uv*2048.-vec2(1004.,418.);
        d.y+=.222*d.x;
        float shape=pow(abs(d.x)/8.2,2.)+abs(d.y)/(1.2+4.8*song);
        c=mix(c,mix(vec3(.32,.125,.137),vec3(.831,.33,.283),smoothstep(-.22,2.44,d.y)),song*(1.-smoothstep(.71,1.11,shape)));
    }
    float rim=pow(1.-abs(normalize(N).z),2.);
    float beam=exp(-abs(P.x+.43*P.y+431.-artTime*31.)*.007);
    c*=vec3(.976,.97,.973)+.019*normalize(N).y;
    if(style==0)c*=vec3(.996,.983,.961);
    if((style>=10&&artTime>=88.)||((style==8||style==9)&&artTime>40.)){
        float cheek=smoothstep(.48,.86,dot(c,vec3(.26,.63,.11)));
        c*=mix(vec3(.962,.971,1.),vec3(.908,.879,.898),cheek);
        c+=vec3(.066,.034,.011)*pow(1.-abs(normalize(N).z),2.);
    }
    c+=accent*(.082*beam+.119*rim);
    col=vec4(c,smoothstep(style==0?.43:.16,.93,mat));
}

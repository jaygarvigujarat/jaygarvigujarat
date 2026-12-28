"""Example scenes made for earlier stories. Copy ideas and parts from here, but never publish the same scene twice."""
from jgg3d import *

def phone(x,y,z,rot=0,screen="#0d2b45",s=1.,tilt=0):
    o=box(x,y,z,1.5*s,3.1*s,.16*s,M("#1a1c20",.3,.6),.07*s,(tilt,0,rot)); p=box(x,y,z+.155*s,1.4*s,2.98*s,.012*s,M(screen,.08,emit=.9),.004,(tilt,0,rot)); return o
def road(w=7,L=300,y0=-20,mat=None):
    box(0,y0+L/2,-.1,w,L,.12,mat or M("#3b3c3f",.85,c2="#2d2e31",ns=2,bump=.5,bs=60),0)
    y=M("#e9e6da",.7)
    for i in range(int(L/6)): box(0,y0+i*6,.021,.15,3,.004,y,0)
    for s in(-1,1): box(s*(w/2-.25),y0+L/2,.021,.12,L,.004,y,0)
def pylon(x,y,s=1): cyl(x,y,.02,.24*s,.04*s,M("#e8561c",.6)); cyl(x,y,.05*s,.17*s,.62*s,M("#e8561c",.6),r2=.04*s); cyl(x,y,.27*s,.128*s,.13*s,M("#f7f7f7",.3,emit=.05),r2=.1*s)
def hills(y=160,h=22,c="#6f7f86",c2="#8494a0",seed=4): return land(500,260,lambda X,Y:h*np.clip(noise2(X*.012+60,Y*.012+60,6,seed,True)-.35,0,9)*np.exp(-(Y/70)**2),M(c,.95,c2=c2,ns=.05),(0,y,-2))
@scene
def sim_phone():
    desk("#b9b2a6","#a39b8d"); phone(-1.0,.3,.02,16,"#0f7a52")
    for i,(u,v,w) in enumerate(((-.25,.95,.75),(.25,.55,.85),(-.2,.15,.8),(.2,-.25,.9),(-.25,-.65,.65))):
        a=math.radians(16); box(-1+u*math.cos(a)-v*math.sin(a),.3+u*math.sin(a)+v*math.cos(a),.19,w,.26,.012,M("#e8f7ee" if i%2 else "#bfeccf",.4,emit=.8),.01,(0,0,16))
    V=[(-.55,-.75),(.55,-.75),(.55,.4),(.2,.75),(-.55,.75)]
    def sim(x,y,z,r,c):
        prism([(a,b) for a,b in V],0,.05,M(c,.4),.02,(x,y,z),(90,0,r)); g=GOLD(.3); q=math.radians(r)
        for i in(-1,0,1):
            for j in(-1,0,1):
                u,v=i*.2,-.18+j*.2; box(x+u*math.cos(q)-v*math.sin(q),y+u*math.sin(q)+v*math.cos(q),z+.045,.18,.18,.02,g,.01,(0,0,r))
    sim(1.3,-.5,.07,-20,"#f2f2f2"); sim(2.4,.8,.07,24,"#d63b3b"); rod((.55,-1.9,.05),(1.35,-1.75,.05),.025,STEEL()); tor(.42,-1.92,.05,.13,.025,STEEL())
    cam((.4,-5.6,4.2),(.45,-.05,0),50,3.2); return .1
@scene
def telecom_tower():
    sky(5,-25,.16,.7,2.5); land(300,200,lambda X,Y:.6*noise2(X*.04+50,Y*.04+50,4,2),M("#4d4a2c",.95,c2="#39371f",ns=.4)); s=M("#c4423a",.5); w=M("#e9e9e9",.5); H=34
    def P(k,h): q=2.6*(1-h/H*.78); return ((-q,-q),(q,-q),(q,q),(-q,q))[k]
    n=14
    for i in range(n):
        a,b=i*H/n,(i+1)*H/n; m=s if i//2%2==0 else w
        for k in range(4):
            p,q=P(k,a),P(k,b); r1,r2=P((k+1)%4,a),P((k+1)%4,b); rod((*p,a),(*q,b),.11,m,8); rod((*p,a),(*r2,b),.05,m,6); rod((*r1,a),(*q,b),.05,m,6); rod((*q,b),(*r2,b),.05,m,6)
    for h in(24,28.5,32.5):
        for k in range(6):
            a=k*1.047; box(1.7*math.cos(a),1.7*math.sin(a),h,.35,.18,2.4,w,.05,(0,0,math.degrees(a)+90))
    for h,a in((21,-100),(26.8,-60)): lathe([(0,0),(.7,.12),(1,.35),(1,.5),(0,.5)],1.3*math.cos(math.radians(a)),1.3*math.sin(math.radians(a))-.5,h,w,rot=(90,0,a+90))
    rod((0,0,34),(0,0,38),.05,w); sph(0,0,38,.16,M("#ff2a1a",.4,emit=30))
    for i in range(16): tree(random.uniform(-45,45),random.uniform(18,60),0,random.uniform(4,8),dens=1500)
    cam((9,-34,3),(1.5,0,18),26); return .8
@scene
def snow_mountain():
    sky(22,60,.12,.35,.5); sn=M("#f3f7fb",.6,bump=.3,bs=2)
    t=M("#e9f0f6",.7); N=t.node_tree.nodes; L=t.node_tree.links; g=N.new("ShaderNodeNewGeometry"); s=N.new("ShaderNodeSeparateXYZ"); r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.56; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=lin("#4b4a4d"); r.color_ramp.elements[1].color=lin("#f2f6fa"); L.new(g.outputs["Normal"],s.inputs[0]); L.new(s.outputs[2],r.inputs[0]); L.new(r.outputs[0],N["Principled BSDF"].inputs[0])
    land(260,700,lambda X,Y:46*np.clip(noise2(X*.017+62.3,Y*.017+60,8,11,True)-.5,0,9)*np.clip((Y+95)/70,0,1),t,(0,130,-3)); land(140,300,lambda X,Y:.8*noise2(X*.06+40,Y*.06+40,4,5)-.03*np.clip(Y,0,99),sn)
    g=M("#20382a",.9)
    for i in range(38):
        x=random.uniform(-30,30); y=random.uniform(6,44)
        if abs(x)>3+y*.12: pine(x,y,-.8,random.uniform(4,7.5),g,sn)
    cam((0,-12,3),(0,60,14),30); return .1
@scene
def diamonds():
    plain("#c9d8f2",.9); flat(M("#1a1f4a",.6,bump=.15,bs=30),60); lamp(-4,-2,6,900,.7); lamp(4,1,6,900,.6,"#dfeaff"); lamp(0,5,4,500,1); lamp(1,-5,3,250,.5)
    g=M("#ffffff",0,trans=1,ior=2.42,disp=.35)
    def dia(x,y,z,s,rot):
        n=8; V=[];R=[(.55,.33,.5),(1,0,0),(1,-.05,0)]
        for r,h,o in R: V+=[(r*math.cos((i+o)*2*math.pi/n),r*math.sin((i+o)*2*math.pi/n),h) for i in range(n)]
        V+=[(0,0,-.86)]; F=[tuple(range(n))]
        for i in range(n): j=(i+1)%n; F+=[(i,n+i,n+j),(i,n+j,j),(n+i,2*n+i,2*n+j,n+j),(2*n+i,3*n,2*n+j)]
        o=mesh(V,F,g,loc=(x,y,z),rot=rot); o.scale=(s,s,s)
    dia(0,-.5,.62,.75,(32,0,10)); 
    for i in range(44):
        s=random.uniform(.16,.4); a=random.random()*6.28; r=random.uniform(.9,4.2); dia(r*math.cos(a)*1.3,.6+r*math.sin(a)*.8,s*.6,s,(random.uniform(20,60),random.uniform(-40,40),random.uniform(0,360)))
    cam((0,-6,2.8),(0,.1,.3),50,2.8,(0,-.6,.6)); return .2
@scene
def bat_ball():
    sky(4,-20,.17,.6,2.5); fz=lambda X,Y:0*X; flat(M("#3f5a24",.95,c2="#56712f",ns=.5),300); blades(area(-7,7,-3.2,12),60000,.09,.006,LEAF("#4a7027","#7c9a3d"))
    w=M("#d9b98a",.45,c2="#c39e69",ns=3,bump=.1,bs=5,stretch=(14,14,1))
    prism([(-.54,0),(.54,0),(.54,2.9),(.2,3.35),(-.2,3.35),(-.54,2.9)],-.12,.24,w,.05,(-1.0,.6,.12),(-14,8,0)); rod((-1.0+.47,.6+.83,3.35),(-1.0+.66,.6+1.18,4.65),.1,M("#22242a",.8,bump=.5,bs=20))
    for i in(-1,0,1): cyl(1.9+i*.34,2.4,0,.065,3.0,w,.02)
    for i in(-.5,.5): rod((1.9+i*.34-.15,2.4,3.05),(1.9+i*.34+.15,2.4,3.05),.045,w)
    ball(.55,-.6,.34,.34); cam((.4,-6.2,.95),(.3,1,1.75),40,2.5,(.3,-.3,1)); return 1.2
def ball(x,y,z,r,rot=(20,30,0)):
    sph(x,y,z,r,M("#8e1418",.28,coat=.6,bump=.1,bs=20),seg=64); s=M("#efe6d2",.8)
    from mathutils import Euler
    e=Euler([math.radians(a) for a in rot])
    for d in(-.1,-.05,.05,.1):
        q=math.sqrt(1-d*d)
        for i in range(44):
            a=i/44*2*math.pi; p=e.to_matrix()@Vector((q*math.cos(a),q*math.sin(a),d)); u=e.to_matrix()@Vector((-math.sin(a),math.cos(a),0)); c=Vector((x,y,z))+p*r*1.003; rod(c-u*r*.04,c+u*r*.04,r*.014,s,6)
@scene
def pipeline():
    sky(28,120,.12,.35,1.4); sd=M("#b89566",.95,c2="#9a7a4f",ns=.6,bump=.5,bs=20); land(300,400,lambda X,Y:.5*noise2(X*.05+50,Y*.05+50,5,8)*np.clip(abs(X)/6-.5,0,1),sd)
    p=M("#3d6f96",.45,c2="#35617f",ns=2); fl=M("#8a8d90",.5,.8)
    for i in range(12):
        y=-6+i*8; rod((0,y,1.35),(0,y+7.8,1.35),1.05,p,64)
        for q in(y+.05,y+7.7): o=rod((0,q,1.35),(0,q+.13,1.35),1.25,fl,64)
        for q in(y+2,y+6): box(0,q,-.3,2.6,.7,.75,M("#a5a29a",.9,bump=.4,bs=12),.04)
        for k in range(12): a=k*math.pi/6; rod((1.16*math.cos(a),y-.0,1.35+1.16*math.sin(a)),(1.16*math.cos(a),y+.24,1.35+1.16*math.sin(a)),.05,STEEL(),6)
    rod((-6.2,2,.95),(-6.2,9.8,.95),1.05,p,64); 
    ring=M("#25303a",.7)
    for y in(1.98,): lathe([(1.05,0),(1.05,.02),(.95,.02),(.95,0)],-6.2,y,.95,fl,rot=(90,0,0)); cyl(-6.2,y+.0,.94,.95,.02,ring,rot=(90,0,0))
    G=LEAF("#6f7a3a","#8d8f4a")
    for i in range(26):
        x=random.choice([-1,1])*random.uniform(5,30); y=random.uniform(6,60); leafball(x,y,.5,random.uniform(.5,1.1),500,.09,G)
    cam((-4.4,-9.5,2.7),(-.9,10,1.5),32); return .1
@scene
def car_keys():
    desk("#8b8f94","#74787d"); paper(-1.1,.6,0,2.5,3.3,10,17,n=4); rod((-.2,-1.35,.13),(1.6,-1.9,.13),.055,M("#1b2c5a",.25,coat=1)); cyl(1.68,-1.925,.13-.0,.03,.0,STEEL()) if 0 else None
    bk=M("#16181b",.35,coat=.4); box(1.6,.1,.02,.85,1.55,.26,bk,.13,(0,0,-22))
    for i,c in enumerate(("#d8d8d8","#d8d8d8","#c9392e")): a=math.radians(-22); v=.42-i*.38; cyl(1.6-v*math.sin(a),.1+v*math.cos(a),.27,.14,.03,M(c,.5),.01)
    s=STEEL(.22); tor(1.2,1.12,.12,.34,.03,s); prism([(-.1,0),(.1,0),(.1,.95),(.04,1.08),(-.1,.98),(-.1,.8),(-.04,.74),(-.1,.66),(-.1,.5),(-.03,.43),(-.1,.34)],0,.05,s,.005,(.75,1.35,.05),(90,0,55)); cyl(.95,1.2,.05,.27,.08,bk,.03)
    cam((.5,-5.4,4.0),(.35,.05,0),50,3.2); return .1
@scene
def envelope_phone():
    desk("#d8cbb8","#c4b59f"); phone(1.35,.2,.02,-14,"#e8eef6")
    a=math.radians(-14); g=lambda u,v:(1.35+u*math.cos(a)-v*math.sin(a),.2+u*math.sin(a)+v*math.cos(a)); x,y=g(0,.35); box(x,y,.19,.95,.62,.03,M("#f4f7fb",.4,emit=.5),.01,(0,0,-14)); b=M("#d2453a",.5)
    for s in(-1,1): p,q=g(s*.45,.62),g(0,.28); rod((*p,.23),(*q,.23),.03,b,8)
    x,y=g(0,-.5); box(x,y,.19,.8,.24,.02,M("#2f7ad0",.4,emit=.6),.01,(0,0,-14))
    w=M("#fbf8f1",.7); box(-1.5,.1,.0,2.7,1.8,.05,w,.01,(0,0,9)); a=math.radians(9); g=lambda u,v:(-1.5+u*math.cos(a)-v*math.sin(a),.1+u*math.sin(a)+v*math.cos(a))
    P=[g(-1.33,.88),g(1.33,.88),g(0,-.2)]; mesh([(*p,.055) for p in P[:2]]+[(*P[2],.11)],[(0,2,1)],M("#efe9dc",.7)); text("@",*g(0,.05),.17,.55,M("#c23b2e",.4),(0,0,9),.03)
    cyl(-2.6,2.2,0,.42,.72,M("#b9553a",.8),r2=.52); leafball(-2.6,2.2,1.15,.6,500,.16,LEAF()); cam((.0,-5.5,4.3),(0,.25,0),50,3.4); return -.1
@scene
def border_gate():
    sky(8,-30,.15,.65,2.4); road(8,300,-20); G=LEAF("#5c7035","#7f8a48"); flat(M("#5d6438",.95,c2="#737245",ns=.3),400,-.12); blades(lambda n:np.array([(random.choice([-1,1])*random.uniform(4.3,16),random.uniform(-7,30),-.1) for _ in range(n)]),24000,.4,.012,G)
    r=M("#cf2f2a",.45); w=M("#f4f4f2",.45)
    for i in range(12): a=-4.2+i*.72; rod((a,6,1.2),(a+.72,6,1.2),.085,r if i%2 else w)
    box(-4.6,6,0,.5,.5,1.5,M("#d9b52a",.5),.03); box(4.8,6,0,.22,.22,1.25,w,.02); cyl(0,5.9,.92,.42,.05,r,rot=(90,0,0)); box(0,5.83,1.12,.55,.03,.13,w,0)
    for s in(-1,1):
        for i in range(14): x=s*(5.4+i*2.1); rod((x,8,0),(x,8,2.7),.05,STEEL(.6),8)
        for h in np.linspace(.3,2.6,8): rod((s*5.4,8,h),(s*33,8,h),.013,STEEL(.6),6)
        for i in range(130): tor(s*(5.4+i*.2),8,2.95,.26,.01,STEEL(.4),(0,90,18))
    box(-8.4,11,0,3.4,3.4,2.8,M("#d9d3c0",.8),.04); box(-8.4,11,2.8,4.2,4.2,.25,M("#7a3a2c",.8),.04); box(-8.0,9.28,1,1.3,.06,1,M("#26323c",.1),.0)
    for i in range(16): tree(random.choice([-1,1])*random.uniform(10,34),random.uniform(24,70),0,random.uniform(5,9),dens=1800)
    cam((1.4,-7.5,1.6),(-.4,6,1.7),32); return .9
@scene
def test_match():
    sky(42,150,.12,.3); flat(M("#4f7a2c",.95,c2="#658f38",ns=.25),400); box(0,8,-.02,3.05,24,.03,M("#c7b083",.95,c2="#b0976a",ns=2,bump=.3,bs=30),0); w=M("#dcc08e",.45)
    for y,s in((0,1),(20,1)):
        for i in(-1,0,1): cyl(i*.115,y,0,.02,.72,w,.004,n=24)
        for i in(-.5,.5): rod((i*.115-.05,y,.735),(i*.115+.05,y,.735),.013,w,12)
    ball(.36,-.35,.05,.05); box(0,-.0-.5,.012,2.6,.03,.003,WHITE(),0)
    blades(lambda n:np.array([(random.choice([-1,1])*random.uniform(1.53,3.4),random.uniform(-1.6,6),0) for _ in range(n)]),40000,.035,.002,LEAF("#4c7a26","#79a03e"))
    cr=["#d9534a","#e8c34a","#4a7fd0","#f2f2f2","#3fa36a","#e08a3a","#2c3140"]; ms=[M(c,.8) for c in cr]
    for r in range(11):
        R=70+r*1.6
        lathe([(R,1.5+r*.9),(R+1.6,1.5+r*.9),(R+1.6,2.4+r*.9)],0,0,0,M("#9aa1a8",.9),96)
        for i in range(120): a=math.radians(38+104*i/120+random.random()*.8); sph(R*math.cos(a),R*math.sin(a),2.2+r*.9,.42,random.choice(ms),seg=6)
    lathe([(68,0),(68,1.4)],0,0,0,M("#1f4f8a",.5),96); lathe([(84,17),(74,20),(74,20.5),(86,19)],0,0,0,M("#e8ecef",.5),96)
    cam((.42,-1.75,.32),(.02,1.2,.46),32,4,(0.1,0,.5)); return .1

@scene
def night_triangle():
    plain("#0b1426",.35); road(8,200,-20); flat(M("#23281c",.95),400,-.12); rd=M("#e0261c",.35,emit=1.2); w=M("#f5f0e6",.4,emit=.3)
    for R,m,y in((.62,rd,0),(.4,w,-.012)):
        P=[(R*math.cos(math.radians(a)),.42+R*math.sin(math.radians(a))) for a in(90,210,330)]; prism(P,y-.02,.02,m,.02,loc=(.7,2.2,0))
    box(.7,2.25,.02,.9,.25,.05,M("#222",.6)); [pylon(-1.6+i*.0-.35*i,3.2+i*3.2,1.1) for i in range(5)]
    for i in range(9):
        for s in(-1,): x=6; y=4+i*16; rod((x,y,0),(x,y,6.5),.07,STEEL(.5),10); rod((x,y,6.5),(x-1.8,y,6.8),.05,STEEL(.5),8); box(x-2,y,6.68,.7,.25,.1,M("#ffd9a0",.4,emit=25),.02); bulb(x-2,y,6.4,420,"#ffc27a",.15)
    lamp(0,-6,2.2,160,1,"#dbe6ff",(0,6,0)); cam((-.4,-3.6,1.05),(.2,6,1.1),32,4,(.7,2.2,.5)); return .9
@scene
def highway_dawn():
    sky(5,8,.16,.55,3); road(11,500,-20); flat(M("#5c6a3a",.95,c2="#76723f",ns=.1),900,-.12); hills(h=16)
    s=STEEL(.45)
    for x in(-6.1,6.1):
        for z in(.55,.75): rod((x,-10,z),(x,240,z),.1,s,10)
        for i in range(60): box(x*1.02,-10+i*4,-.1,.12,.12,.95,s,0)
    blades(lambda n:np.array([(random.choice([-1,1])*random.uniform(6.5,14),random.uniform(-6,30),-.1) for _ in range(n)]),20000,.35,.012,LEAF("#66743a","#8c8a4b"))
    for i in range(22): tree(random.choice([-1,1])*random.uniform(16,50),random.uniform(20,150),0,random.uniform(5,10),dens=1500)
    cam((-2.2,-8,2.0),(.6,30,1.6),34); return .8
@scene
def steel_bridge():
    sky(30,140,.12,.45); road(13,160,-10); s=M("#7f8d96",.55,.3,c2="#707d86",ns=1); sea("#2b5563",.1,.4,500,300,-18)
    for x in(-8,8):
        N=14; top=lambda i:7+9*math.exp(-((i-4)/1.6)**2)+9*math.exp(-((i-12)/1.6)**2); q=[(x,-6+i*8,top(i)) for i in range(N)]
        for i in range(N): rod((x,-6+i*8,0),q[i],.22,s,8)
        for i in range(N-1):
            rod(q[i],q[i+1],.32,s,8); rod((x,-6+i*8,0),(x,2+i*8,0),.32,s,8); rod((x,-6+i*8,0) if i%2 else q[i],q[i+1] if i%2 else (x,2+i*8,0),.18,s,8)
        for z in(.6,1.1): rod((x*.86,-10,z),(x*.86,110,z),.05,s,8)
    for i in range(2,14): rod((-8,-6+i*8,8),(8,-6+i*8,8),.2,s,8)
    r=M("#e2571c",.5); w=M("#f4f4f4",.5)
    for bx in(-3.6,0,3.6):
        for z in(.55,1.0):
            for i in range(8): box(bx-1.31+i*.375,5,z,.375,.05,.28,r if i%2 else w,0)
        for s2 in(-1.2,1.2): rod((bx+s2,4.7,0),(bx+s2,5,1.35),.04,M("#555"),8); rod((bx+s2,5.3,0),(bx+s2,5,1.35),.04,M("#555"),8)
    for x in(-5.2,-1.8,1.8,5.2): pylon(x,3.4,1.2)
    cam((-1.6,-7,2.0),(.3,12,3.6),28); return .1
@scene
def round_parliament():
    sky(26,140,.12,.4); st=M("#d2ab7e",.85,c2="#bf9467",ns=.4,bump=.2,bs=10); flat(M("#5f8a3a",.95,c2="#75994a",ns=.3),600); box(0,-20,.0,12,70,.03,M("#c9a98a",.9),0)
    cyl(0,60,0,33,2.4,st,n=160); cyl(0,60,2.4,27,11,M("#b88f62",.9),n=160); cyl(0,60,12.2,32,1.6,st,.1,n=160); cyl(0,60,13.8,30,2.6,st,n=160); lathe([(12,0),(11.5,1.6),(9,3.3),(5,4.6),(0,5)],0,60,16.2,M("#cbb08c",.7)); 
    for i in range(72):
        a=2*math.pi*i/144+math.pi; cyl(31*math.cos(a),60+31*math.sin(a),2.4,.62,9.8,st,r2=.54,n=16)
    rod((0,60,21),(0,60,29),.12,WHITE()); 
    for j,c in enumerate(("#138808","#ffffff","#ff9933")): box(1.7,60,26.2+j*.8,3.3,.05,.8,M(c,.8),0)
    for i in range(12): sph(-22+i*4,20,.4,1.2,LEAF("#3b6a24"),(1.5,1,.8),16) if abs(-22+i*4)>7 else 0
    for x,y in((-34,34),(-40,26),(36,32),(43,24)): tree(x,y,0,12,dens=5000)
    cam((-5,-17,4.2),(0,60,9),34); return -.35
@scene
def heat_thermometer():
    sky(16,-14,.2,.15,4); e=M("#a5673a",.95,c2="#7f4a28",ns=1,bump=.8,bs=5); N=e.node_tree.nodes; L=e.node_tree.links; v=N.new("ShaderNodeTexVoronoi"); v.feature="DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value=1.3; c=N.new("ShaderNodeTexCoord"); L.new(c.outputs["Object"],v.inputs["Vector"]); r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.01; r.color_ramp.elements[1].position=.06; L.new(v.outputs[0],r.inputs[0]); b=N["Bump"]; L.new(r.outputs[0],b.inputs["Height"]); b.inputs["Distance"].default_value=.12; b.inputs["Strength"].default_value=1; flat(e,500)
    box(-.9,1,0,1.05,.16,4.1,M("#f3ede0",.5),.12); rod((-.9,.86,.75),(-.9,.86,3.75),.06,M("#ffffff",.05,trans=.7)); rod((-.9,.85,.6),(-.9,.85,3.1),.05,M("#d4201a",.3,emit=.4)); sph(-.9,.84,.52,.17,M("#d4201a",.2,emit=.3)); k=M("#333",.8)
    for i in range(25): z=.95+i*.11; box(-.62,.91,z,.2 if i%5==0 else .11,.01,.014,k,0)
    for i,t in enumerate((0,10,20,30,40,50)): text(str(t),-1.17,.9,.955+i*.55,.15,k,ext=.002)
    m=M("#5d452f",.9,bump=.6,bs=10); rod((3.6,7,0),(3.4,7,2.6),.17,m); 
    for a,b in(((3.4,7,2.4),(2.3,7,3.8)),((3.4,7,2.5),(4.5,7.2,3.9)),((2.8,7,3.2),(2.7,7,4.3)),((4,7.1,3.3),(4.9,7,3.5)),((3.4,7,2.6),(3.5,6.8,4.4))): rod(a,b,.07,m,8)
    cam((.7,-6.3,1.9),(.6,2,2.15),34,5,(-.9,1,2)); return -.5
@scene
def classroom():
    plain("#e8eef5",.5); box(0,4,-.1,12,14,.1,M("#b9a78c",.5,c2="#a8957a",ns=1),0); wl=M("#efe6cf",.9); box(0,9,0,12,.2,4.2,wl,0); box(-6,3,0,.2,13,1,wl,0); box(-6,3,2.9,.2,13,1.3,wl,0); box(6,4,0,.2,14,4.2,wl,0)
    for y in(-1,2,5,8.4): box(-6,y,1,.2,.35,2,wl,0)
    lamp(-9,3.5,3.4,2600,6,"#fff0d2",(0,4,.6)); lamp(0,-3,4.5,350,5); w=wood("#8f6238","#5f3d20"); sb=M("#5a6b74",.4,.5)
    box(0,8.88,1.15,6.4,.06,1.9,wood("#6b4526"),.02); box(0,8.84,1.25,6.1,.06,1.7,M("#1f4a3a",.75,c2="#2b5847",ns=1.2),0); ch=M("#eef0ea",1)
    for i,l in enumerate((3.2,4.1,2.4)): box(-2.6+l/2,8.79,2.5-i*.36,l,.01,.03,ch,0)
    for a,b in(((1.5,1.5),(2.6,1.5)),((2.6,1.5),(2.05,2.4)),((2.05,2.4),(1.5,1.5))): rod((a[0],8.79,a[1]),(b[0],8.79,b[1]),.015,ch,6)
    for r in range(4):
        for c in range(3):
            x=-3.4+c*3.4; y=.3+r*1.9; box(x,y,.78,2.2,.6,.05,w,.01); box(x,y+.0,.55,2.1,.5,.03,w,0); box(x,y-.75,.46,2.2,.36,.05,w,.01)
            for u in(-.95,.95): box(x+u,y,0,.06,.5,.78,sb,0); box(x+u,y-.75,0,.06,.3,.46,sb,0); box(x+u,y-.35,.05,.05,.9,.05,sb,0)
            if (r+c)%2: box(x+.3,y,.83,.5,.36,.05,M(random.choice(["#c0392b","#2b6cb0","#d69e2e","#2f855a"]),.6),.01,(0,0,random.uniform(-12,12)))
    cam((1.6,-4.4,2.05),(-.4,5,1.2),28); return .3
@scene
def snow_hut():
    plain("#26395c",.8); sn=M("#dfe9f5",.7,bump=.3,bs=3); land(160,300,lambda X,Y:1.1*noise2(X*.05+44,Y*.05+44,4,9)+np.clip(Y-14,0,99)*.38,sn); w=wood("#5a3b24","#38230f")
    def hut(x,y,z,s):
        box(x,y,z,4.6*s,3.8*s,2.3*s,w,.02); prism([(-2.8*s,2.1*s),(0,4.1*s),(2.8*s,2.1*s)],-2.2*s,4.4*s,w,loc=(x,y,z)); 
        for q in(-1,1): prism([(0,4.15*s),(q*3.1*s,1.95*s),(q*3.1*s,2.3*s),(0,4.6*s)],-2.5*s,5*s,sn,.08,(x,y,z))
        for u in(-1.2,1.2): box(x+u*s,y-1.92*s,z+.9*s,.8*s,.06,.9*s,M("#ffb75c",.5,emit=7),0); bulb(x+u*s,y-2.7*s,z+1.3*s,60,"#ffb060",.3)
    hut(-1.5,8,.1,1.15); hut(9,16,2.0,.9); hut(-12,19,3,.9); hut(3,25,5,.8); g=M("#1c3227",.9)
    for i in range(46):
        x=random.uniform(-34,34); y=random.uniform(12,50); pine(x,y,max(0,(y-14)*.38)-.3,random.uniform(4,8),g,sn) if abs(x+1.5)>6 or y>32 else 0
    f=M("#ffffff",.9,emit=.25)
    for i in range(260): sph(random.uniform(-7,7),random.uniform(-6,6),random.uniform(0,7),random.uniform(.012,.03),f,seg=6)
    cam((1.5,-9,2.2),(-.2,9,2.9),32); return .7
@scene
def park_bench():
    sky(24,60,.12,.3,1.5); flat(M("#7f7348",.95,c2="#90804f",ns=.4),300); box(.5,8,.0,2.6,60,.03,M("#a79c8b",.95,c2="#8f8574",ns=2,bump=.5,bs=12),0); w=wood("#6f553b","#4b3826"); k=M("#34383a",.6,.7)
    for i in range(3): box(-2.4,3.4+.17*i-.17,.5,2.4,.14,.05,w,.015)
    for i in range(3): box(-2.4,3.72+i*.03,.72+i*.17,2.4,.05,.13,w,.015,(-10,0,0))
    for x in(-3.4,-1.4): box(x,3.4,0,.07,.5,.5,k,.01); rod((x,3.65,.4),(x,3.82,1.25),.035,k)
    c=["#b5742f","#8a5a26","#c99a3f","#7a4a22"]
    for cc in c:
        P=[]; 
        for i in range(320): P.append((random.uniform(-5,5),random.uniform(-3,12),.04))
        P=np.array(P); V=[];F=[]
        for i,p in enumerate(P): a=random.random()*6.3; s=random.uniform(.05,.09); d=np.array([math.cos(a),math.sin(a),0]); e=np.array([-d[1],d[0],0]); V+=[p-d*s,p+e*s*.5+[0,0,.03],p+d*s,p-e*s*.5+[0,0,.02]]; F.append((4*i,4*i+1,4*i+2,4*i+3))
        mesh(V,F,M(cc,.8))
    blades(lambda n:np.array([(x,y,0) for x,y in((random.uniform(-9,9),random.uniform(-3,16)) for _ in range(n)) if not -.9<x<1.9]),26000,.16,.008,LEAF("#8b8a45","#a99a55"))
    for x,y,h in((-6.5,9,6),(5,7,5.5),(-4,17,7),(7,17,7),(3.4,26,8),(-9,26,8)): tree(x,y,0,h,LEAF("#6d7434","#94873f"),dens=2600)
    cam((1.1,-3.2,1.45),(-1.0,5,1.05),32); return .1
@scene
def winter_city_night():
    plain("#111b33",.55); flat(M("#c3cfdf",.8,bump=.3,bs=3),600); random.seed(4); W=M("#ffcf86",.5,emit=3); D=M("#1c2434",.15); sn=M("#dbe6f4",.8)
    for r,(y,n) in enumerate(((22,5),(40,8),(62,12))):
        for i in range(n):
            x=(i-(n-1)/2)*(11+r)+random.uniform(-1,1); h=random.choice([13,17,21,26])+r*4; b=M(random.choice(["#5b6170","#6d6a6a","#525c6c"]),.9,bump=.2,bs=8); box(x,y,0,9,7,h,b,.03); box(x,y,h,9.2,7.2,.35,sn,.1)
            for a in range(6):
                for f in range(int(h/2.4)-1): box(x-3.6+a*1.45,y-3.52,1.4+f*2.4,.75,.05,1.2,W if random.random()<.16 else D,0)
    for x in(-9,-3,3.4,10): tree(x,13,0,5,sn,M("#2a2422",.9),700)
    f=M("#ffffff",.9,emit=.3)
    for i in range(300): sph(random.uniform(-9,9),random.uniform(-6,9),random.uniform(0,9),random.uniform(.012,.035),f,seg=6)
    lamp(-20,-10,30,5000,8,"#9db8ea",(0,20,5)); cam((0,-13,2.4),(0,25,9.5),30); return 1.1
@scene
def miner_helmet():
    plain("#20242c",.5); co=M("#17171a",.35,c2="#0d0d10",ns=3,bump=.6,bs=5); random.seed(3)
    for i in range(230): x=random.uniform(-6,6); y=random.uniform(-2.5,6); rock(x,y,max(0,(y)*.18)-.15,random.uniform(.25,.62),co,i,(1,1,.8))
    flat(M("#0e0e10",.9),40,-.2); y=M("#f0b414",.3,coat=.5)
    lathe([(1.35,0),(1.3,.06),(1.1,.08),(1.08,.4),(.98,.75),(.75,1.05),(.4,1.23),(0,1.28)],0,-.4,.5,y,sc=(1,1.18,1)); box(0,-.4,1.72,.22,1.5,.09,y,.05); box(0,-1.62,1.05,.55,.18,.4,M("#26282c",.5),.05)
    cyl(0,-1.8,.98,.26,.18,M("#33363b",.4,.6),.02,(90,0,0)); cyl(0,-1.9,1.03,.21,.05,M("#fff3d0",.2,emit=22),rot=(90,0,0)); bulb(0,-2.15,1.05,55,"#ffe6b0",.12)
    lamp(-5,-3,6,650,2.5,"#ffe9c8"); lamp(5,3,5,350,3,"#9fc0ff"); cam((2.1,-6.2,2.7),(.1,-.4,.95),45,4); return .7
@scene
def rubber_stamp():
    desk(); paper(.3,.3,0,3.0,3.6,-8,16,n=4); r=M("#a8201c",.6)
    tor(.85,-.55,.052,.5,.02,r,sc=(1,1,.1)); tor(.85,-.55,.052,.38,.012,r,sc=(1,1,.1)); text("NOTARY",.85,-.55,.052,.17,r,(0,0,-8),.002)
    w=wood("#7a3d1c","#4a210d"); lathe([(0,0),(.46,0),(.46,.12),(.4,.16),(.4,.3),(.2,.42),(.13,.7),(.2,.95),(.3,1.15),(.28,1.38),(.15,1.5),(0,1.52)],2.35,-.7,0,w); box(-2.35,-.7,0,1.3,.95,.12,M("#2b2f36",.4,.5),.05,(0,0,12)); box(-2.35,-.7,.12,1.1,.76,.05,M("#6e1512",.9),.03,(0,0,12))
    rod((-1.5,-1.55,.06),(.3,-1.75,.06),.05,M("#1b2433",.2,coat=1)); cam((.15,-5.8,4.1),(.05,-.05,.1),50,3.2); return .1

MAR=lambda c:M(c,.7,bump=.8,bs=30)
def garland(a,b,sag,r,n=26):
    m=[MAR("#f08a12"),MAR("#f4b81c")]
    for i in range(n):
        t=i/(n-1); sph(a[0]+(b[0]-a[0])*t,a[1],a[2]+(b[2]-a[2])*t-sag*4*t*(1-t),r,m[i//3%2],seg=14)
@scene
def haveli():
    plain("#2a1c24",.5); st=M("#c9905a",.75,c2="#b67c49",ns=1.5,bump=.2,bs=14); flat(M("#8f6a4a",.3,c2="#7b583b",ns=1),80); Y=5
    def arch(x,w,h):
        P=[(x-w/2-.5,0),(x-w/2,0),(x-w/2,h*.62)]
        for i in range(25): a=math.pi*(1-i/24); q=1+.05*abs(math.sin(4.5*a)); P.append((x+w/2*q*math.cos(a)*(.97),h*.62+h*.34*math.sin(a)**.8*q))
        P+=[(x+w/2,h*.62),(x+w/2,0),(x+w/2+.5,0),(x+w/2+.5,h+1.1),(x-w/2-.5,h+1.1)]; prism(P,Y,.7,st,.03)
        for s in(-1,1): lathe([(.34,0),(.34,.3),(.2,.42),(.18,h*.45),(.3,h*.56),(.34,h*.62)],x+s*(w/2+.25),Y-.15,0,st,20)
        garland((x-w/2,Y-.12,h*.98),(x+w/2,Y-.12,h*.98),.75,.1); lathe([(0,.5),(.09,.45),(.13,.25),(.22,.05),(.24,0),(0,.02)],x,Y+.3,h*.62,BRASS()); rod((x,Y+.3,h*.62+.5),(x,Y+.3,h),.012,BRASS(),6)
    for x in(-4.2,0,4.2): arch(x,3.0,3.9)
    box(0,Y+4,0,16,.2,6,M("#7a2f2a",.9),0); lamp(0,Y+2,4.5,320,3,"#ffb566",(0,Y+3.9,2)); lamp(-3,-3,6,650,3,"#ffd7a6",(0,Y,2)); box(0,Y,5,15,.9,.35,st,.05)
    for i in range(9): diya(-4+i*1.0,1.6+.5*abs(i-4)*.35,0,.75)
    for i in range(240): a=random.random()*6.28; q=random.random()**.5; sph(1.6*q*math.cos(a),2.9+.6*q*math.sin(a),.03,.06,MP[i%3],(1,1,.5),8) if 0 else None
    cam((.6,-6.2,1.7),(0,4,2.1),32); return .6
@scene
def stamps():
    desk("#5a3a24","#3a2414"); en=M("#efe3c8",.85); box(-.6,.4,0,4.6,3.0,.03,en,.01,(0,0,7))
    def stamp(x,y,r,c,k,z=.05):
        w,h=1.15,1.5; P=[]; n=11; m=14
        def sc(a,b,n):
            for i in range(n): 
                for j in(0,.25,.5,.75): t=(i+j)/n; d=.035*max(0,math.sin(math.pi*2*j)) ; yield a[0]+(b[0]-a[0])*t-(b[1]-a[1])*d*.8,a[1]+(b[1]-a[1])*t+(b[0]-a[0])*d*.8
        for a,b,n2 in(((-w/2,-h/2),(w/2,-h/2),n),((w/2,-h/2),(w/2,h/2),m),((w/2,h/2),(-w/2,h/2),n),((-w/2,h/2),(-w/2,-h/2),m)): P+=list(sc(a,b,n2))
        prism([(p[0],p[1]) for p in P],0,.02,M("#fbf8ef",.7),0,(x,y,z),(90,0,r)); q=math.radians(r)
        def pl(pts,c,dz): prism([(p[0],-p[1]) for p in pts],0,.006,M(c,.6),0,(x,y,z+dz+.016),(90,0,r))
        pl([(-.48,-.62),(.48,-.62),(.48,.62),(-.48,.62)],c,.004)
        if k==0:
            pl([(-.4,-.45),(.4,-.45),(.4,-.36),(-.4,-.36)],"#f4e2b8",.009); pl([(-.3,-.36),(.3,-.36),(.3,-.1),(-.3,-.1)],"#f4e2b8",.009)
            pl([(-.24,-.1),(.24,-.1),(.17,.12),(.1,.3),(.04,.42),(0,.5),(-.04,.42),(-.1,.3),(-.17,.12)],"#f4e2b8",.009); pl([(-.07,-.36),(.07,-.36),(.07,-.2),(0,-.13),(-.07,-.2)],"#7a2b1d",.014); pl([(0,.5),(.2,.54),(0,.59)],"#d9331f",.012)
        elif k==1: pl([(-.45,-.4),(-.1,.25),(.08,.0),(.2,.18),(.45,-.4)],"#e9d9a8",.009); pl([(-.03+.13*math.cos(a)+.25,.38+.13*math.sin(a)) for a in np.linspace(0,6.1,20)],"#f7c23c",.009)
        else: pl([(.3*math.cos(a),-.02+.3*math.sin(a)) for a in np.linspace(0,6.1,30)],"#f3c678",.009); pl([(.18*math.cos(a),-.02+.18*math.sin(a)) for a in np.linspace(0,6.1,30)],"#c97b2a",.013)
    stamp(-.9,.35,7,"#a83426",0); stamp(1.35,-.15,-12,"#2f6d8c",1); stamp(2.5,.75,16,"#3d7a4a",2); stamp(.35,-1.1,-5,"#c06a1e",0) if 0 else None
    for q,w in((.62,.02),(.5,.012)): tor(-1.75,.75,.032,q,w,M("#33363d",.8),sc=(1,1,.1))
    for i in range(4): rod((-3.4,.35+i*.13,.035),(-2.4,.47+i*.13,.035),.01,M("#33363d",.8),6)
    lathe([(.52,0),(.52,.07),(.45,.09),(.45,0)],2.2,-1.35,.35,BRASS()); cyl(2.2,-1.35,.37,.45,.03,M("#fff",0,trans=1)); rod((2.6,-1.65,.38),(3.7,-2.5,.2),.07,wood())
    cam((.35,-4.9,4.0),(.35,.0,0),50,3.4); return .3
@scene
def fertiliser():
    sky(30,130,.12,.35); so=M("#7a5536",.98,c2="#5f3f27",ns=1.5,bump=.7,bs=14); land(120,500,lambda X,Y:.13*np.sin(X*6.28/1.1)+.03*noise2(X*2+99,Y*2+99,3,2),so)
    g=LEAF("#4c7a2a","#86a344")
    for r in range(-16,17):
        x=r*1.1+.27
        blades(lambda n:np.array([(x+random.gauss(0,.08),random.uniform(3.2,40),.1) for _ in range(n)]),900,.55,.03,g,.8)
    def sack(x,y,z,rot,flat_=True,c="#eae6d8"):
        m=M(c,.75,bump=.35,bs=25); o=box(x,y,z,1.55,1.0,.44,m,.17,(0,0,rot)); [box(x+q*.83*math.cos(math.radians(rot)),y+q*.83*math.sin(math.radians(rot)),z+.12,.2,.9,.17,m,.05,(0,0,rot)) for q in(-1,1)]
        a=math.radians(rot); p=box(x,y,z+.437,.8,.5,.012,M("#2f7d46",.7),0,(0,0,rot))
    for z,L in((.0,((-2.1,.6),(-.45,.7),(-2.0,1.6),(-.4,1.7))),(.42,((-1.9,.9),(-.5,1.1))),(.84,((-1.15,1.0),))):
        for x,y in L: sack(x,y,z+.12,random.uniform(-6,6))
    p=M("#d8432f",.4); lathe([(0,0),(.42,0),(.55,.75),(.6,.75),(.47,-.02),(0,-.02)],1.6,.3,.15,p); lathe([(0,.62),(.3,.58),(.5,.5)],1.6,.3,.15,M("#f3f3ee",.9,bump=1,bs=40)); 
    for i in range(500): a=random.random()*6.28; q=.46*random.random()**.5; sph(1.6+q*math.cos(a),.3+q*math.sin(a),.15+.64-.25*q,.03,WH,seg=6) if 0 else None
    cam((1.2,-4.6,2.0),(-.2,2.5,.6),34); return .1
@scene
def crane_site():
    sky(12,-40,.15,.5,2); co=M("#a7a299",.9,c2="#928d85",ns=.6,bump=.3,bs=12); flat(M("#8c7354",.95,c2="#745d42",ns=.2,bump=.4,bs=6),600); 
    for f in range(6):
        box(4,26,f*3.3+3,18,13,.35,co,.02)
        for x in(-4.5,0,4.5,9,12.5):
            for y in(20,26,32): box(x,y,f*3.3,.55,.55,3.1,co,.02) if f<5 or y>20 else None
    for x in(-4.5,0,4.5,9,12.5):
        for q in range(5): rod((x-.2+q*.1,20,19.8),(x-.2+q*.1,20,22),.025,M("#6a3e28",.8),6)
    y=M("#e8b21a",.45); q=.8; H=36; X,Y=-12,28
    for i in range(18):
        a,b=i*2,i*2+2
        for u,v in((-q,-q),(q,-q),(q,q),(-q,q)): rod((X+u,Y+v,a),(X+u,Y+v,b),.1,y,6)
        for (u,v),(s,t) in(((-q,-q),(q,-q)),((q,-q),(q,q)),((q,q),(-q,q)),((-q,q),(-q,-q))): rod((X+u,Y+v,a),(X+s,Y+t,b),.06,y,6)
    for i in range(22):
        a,b=X-10+i*2,X-8+i*2
        for v,z in((-.6,H),(.6,H),(0,H+1.3)): rod((a,Y+v,z),(b,Y+v,z),.09,y,6)
        rod((a,Y-.6,H),(b-1,Y,H+1.3),.05,y,6); rod((b-1,Y,H+1.3),(b,Y-.6,H),.05,y,6)
    rod((X,Y,H),(X,Y,H+6),.2,y); rod((X,Y,H+6),(X+24,Y,H+1.3),.05,y,6); rod((X,Y,H+6),(X-9,Y,H+1.3),.05,y,6); box(X-9,Y,H-2.4,2.4,1.6,2.4,co); box(X+1.5,Y-1,H-2.2,1.6,1.8,2.1,WHITE())
    rod((X+17,Y,H),(X+17,Y,25),.04,M("#222"),6); box(X+17,Y,24,3,.8,.5,co)
    s=M("#c9c2b4",.95,bump=.4,bs=9); lathe([(4.5,0),(2.2,1.3),(.4,2.4),(0,2.5)],-9,14,0,s); 
    for i in range(6): box(1.5+i%3*1.0,8.5,.0+i//3*.55,.95,1.8,.5,M("#a5472e",.9,bump=.3,bs=20),.02)
    cam((2.5,-14,3.2),(-.5,26,16),24); return .7
@scene
def standing_water():
    sky(35,150,.12,.3); flat(M("#6b5a3f",.95,c2="#5b4a33",ns=1,bump=.5,bs=20),200); blades(area(-7,7,.8,14),42000,.2,.009,LEAF("#4d7a2a","#7f9d42")); rb=M("#1e1f21",.75,bump=.5,bs=25)
    lathe([(.62,.12),(.6,.3),(.7,.42),(.95,.46),(1.25,.44),(1.38,.32),(1.4,.2),(1.36,.06),(1.2,0),(.8,0),(.66,.05),(.62,.12)],-1.2,.1,0,rb)
    for i in range(48): a=i/48*6.283; box(-1.2+1.385*math.cos(a),.1+1.385*math.sin(a),.1,.06,.09,.28,rb,.01,(0,0,math.degrees(a)))
    wt=M("#5b6b55",.02,ior=1.33); cyl(-1.2,.1,.24,.75,.02,wt)
    b=M("#2f78c4",.35,c2="#2a6cb0",ns=2); lathe([(0,.02),(.55,.02),(.72,1.15),(.78,1.15),(.78,1.2),(.7,1.2),(.52,.08),(0,.08)],1.55,.5,0,b); cyl(1.55,.5,.9,.665,.02,M("#7fa0a8",.02,ior=1.33)); tor(1.55,.42,1.18,.74,.018,STEEL(),(62,0,0))
    leafball(-3.8,3.2,.7,1.1,1500,.13,LEAF()); leafball(4.2,3.6,.8,1.2,1700,.14,LEAF("#356325","#5f8b38"))
    for i in range(7):  # small mosquito-like insects above the water
        x,y,z=-1.5+random.uniform(-.8,1.2),-.2+random.uniform(-.6,.6),.9+random.uniform(0,.9); k=M("#2a221c",.6); sph(x,y,z,.03,k,(2.2,1,1),10); sph(x+.075,y,z+.01,.02,k,seg=8)
        for s in(-1,1): mesh([(x,y,z+.02),(x-.05,y+s*.13,z+.08),(x-.1,y+s*.1,z+.08)],[(0,1,2)],M("#d9d4c8",.3)); [rod((x+q,y,z),(x+q*1.8,y+s*.07,z-.1),.003,k,5) for q in(-.04,0,.04)]
    cam((.35,-5.0,2.3),(.1,.6,.55),42,4.5); return .1
@scene
def waste_bins():
    sky(20,130,.13,.4,2); road_m=M("#55565a",.9,c2="#474849",ns=1.5,bump=.4,bs=30); flat(road_m,200); box(0,6.5,0,40,6,.16,M("#b1a99c",.9,c2="#a0988b",ns=1,bump=.3,bs=10),.03); box(0,9.6,0,40,.4,5,M("#d2b48c",.9,c2="#b89a74",ns=.5,bump=.3,bs=5),0); box(0,9.38,0,40,.05,1.1,M("#8a4b3a",.9),0)
    def bin_(x,y,c,r=0):
        m=M(c,.5,bump=.1,bs=20); prism([(-.55,.12),(.55,.12),(.7,1.7),(-.7,1.7)],-.55,1.2,m,.05,(x,y,.16),(0,0,r)); box(x,y+.05,1.86,1.55,1.45,.12,m,.05,(0,0,r)); 
        for s in(-.5,.5): cyl(x+s,y+.55,.16,.17,.12,M("#1b1b1b",.7),rot=(90,0,90+r))
    bin_(-2.6,5,"#2f8f4e",4); bin_(-.8,5.1,"#2563a8",-3); bin_(3.3,5.2,"#2f8f4e",6)
    B=[M("#17181a",.25,bump=.9,bs=5),M("#1d2a22",.25,bump=.9,bs=5),M("#25324a",.28,bump=.9,bs=5)]
    for i,(x,y,z,r) in enumerate(((.7,4.0,.5,.62),(1.7,4.2,.48,.58),(1.2,4.9,1.0,.55),(2.2,3.5,.4,.48),(.1,3.6,.38,.45),(-1.7,3.7,.45,.52))):
        rock(x,y,z,r*1.15,B[i%3],i+2,(1,1,.9)); cyl(x,y,z+r*.85,.05,.24,B[i%3],r2=.16)
    for i in range(26): box(random.uniform(-3.5,4),random.uniform(1.6,3.4),.01,random.uniform(.1,.3),random.uniform(.1,.25),.015,M(random.choice(["#e9e4d8","#c9a46a","#d8d8d8","#b5533c"]),.8),0,(0,0,random.uniform(0,180)))
    cam((.6,-3.3,1.9),(.35,5,1.0),34); return .3
@scene
def street_lights():
    plain("#101a33",.5); road(9,300,-20); random.seed(5); box(-8.5,130,0,6,300,.15,M("#8b8780",.9),0); box(8.5,130,0,6,300,.15,M("#8b8780",.9),0); s=M("#6a7076",.5,.6)
    for i in range(10):
        y=5+i*13
        for q in(-1,1):
            rod((q*6,y,0),(q*6,y,7),.09,s,10); rod((q*6,y,7),(q*4.3,y,7.4),.06,s,8); off=(q==1 and i in(0,2)); box(q*3.9,y,7.28,1.0,.35,.14,s,.03); box(q*3.9,y,7.26,.8,.26,.03,M("#ffe0ad" if not off else "#30343a",.4,emit=0 if off else 25),0)
            if not off: bulb(q*3.9,y,6.9,900,"#ffc988",.2)
    for q in(-1,1):
        for i in range(8):
            h=random.uniform(9,18); box(q*18,8+i*15,0,11,12.5,h,M(random.choice(["#4e4a4a","#54504a","#474c55"]),.9),.03)
            for f in range(int(h/3)):
                for k in range(4): box(q*12.47,4+i*15+k*2.7,1.6+f*3,.06,1.2,1.4,M("#ffcf8a",.5,emit=2.2) if random.random()<.3 else M("#1a2030",.2),0)
    cam((-1.2,-8,1.9),(.8,20,4.0),30); return .9
@scene
def puja_thali():
    desk("#6b2c22","#4c1b15"); br=BRASS(); lathe([(0,0),(2.0,0),(2.3,.22),(2.36,.24),(2.32,.27),(1.97,.06),(0,.06)],0,0,0,br)
    diya(.2,-1.05,.06,1.1); A=M("#b3261e",.3,c2="#d1732a",ns=1.5,coat=.4)
    def apple(x,y,z,r): lathe([(0,.3*r),(.25*r,.12*r),(.6*r,.12*r),(.95*r,.6*r),(1.0*r,1.05*r),(.8*r,1.55*r),(.45*r,1.72*r),(.12*r,1.6*r),(0,1.45*r)],x,y,z,A); rod((x,y,z+1.45*r),(x+.05,y,z+1.95*r),.02,M("#4a3018"),8)
    apple(-.75,.55,.06,.42); apple(.1,.95,.06,.42); O=M("#ee8a1b",.45,bump=.5,bs=45)
    for x,y in((.95,.5),(.65,1.25)): sph(x,y,.45,.4,O,(1,1,.93))
    Y=M("#f0c833",.5,c2="#dcae22",ns=2)
    for k in range(4):
        P=[(math.cos(a)*1.0,math.sin(a)*1.0) for a in np.linspace(.35,1.75,16)]; pr=None
        for p,q in zip(P,P[1:]): rod((-1.7+p[0]+k*.0,-1.0+p[1]*.9+k*.13,.28+k*.07),(-1.7+q[0],-1.0+q[1]*.9+k*.13,.28+k*.07),.13,Y,14)
    lathe([(0,0),(.35,0),(.5,.25),(.42,.6),(.3,.72),(.38,.82),(.36,.84),(.26,.72),(0,.6)],2.95,.9,0,br); leafball(2.95,.9,1.2,.42,380,.12,LEAF("#3f7a35","#6b9a48"))
    F=[MAR("#f08a12"),MAR("#f6c21f")]
    for i in range(30): a=i/30*6.283; sph(2.75*math.cos(a)*1.0,2.75*math.sin(a),.12,.15,F[i//2%2],seg=14)
    cam((.1,-6.2,4.5),(.15,.05,.2),50,4); return .0
@scene
def rail_tracks():
    sky(5,-10,.17,.6,2.6); flat(M("#4f4a3a",.95,c2="#5e5a40",ns=.2),700,-.5); b=M("#7d766d",.95,c2="#5f5952",ns=9,bump=1,bs=14); st=STEEL(.22); r=M("#6b4a38",.7,.4); cs=M("#a19c92",.9,bump=.3,bs=15)
    for X in(0,4.6):
        prism([(-2.1,-.5),(2.1,-.5),(1.5,-.05),(-1.5,-.05)],-10,300,b,0,(X,0,0))
        for i in range(260): box(X,-9+i*.62,-.12,2.6,.26,.16,cs,.01) if i<150 else None
        for s in(-.8,.8): box(X+s,130,.04,.14,290,.03,r,0); box(X+s,130,.07,.04,290,.12,r,0); box(X+s,130,.19,.08,290,.035,st,0)
    for i in range(900): rock(random.uniform(-1.9,6.4),random.uniform(-6,5),-.03,random.uniform(.03,.08),b,i%7) if i<380 else None
    p=M("#5a5f64",.5,.6)
    for i in range(9):
        y=8+i*20; rod((-3.4,y,-.5),(-3.4,y,7.5),.12,p,10); rod((-3.4,y,6.6),(.2,y,6.9),.05,p,8); rod((-3.4,y,7.4),(.2,y,6.9),.03,p,8); rod((8,y,-.5),(8,y,7.5),.12,p,10); rod((8,y,6.6),(4.4,y,6.9),.05,p,8)
    for X in(0,4.6): rod((X,-10,5.8),(X,300,5.8),.018,p,6); rod((X,-10,6.7),(X,300,6.7),.018,p,6)
    for i in range(20): tree(random.choice([-1,1])*random.uniform(13,50)+2,random.uniform(15,120),-.5,random.uniform(5,9),dens=1300)
    cam((.5,-7.5,1.5),(1.8,30,2.2),30); return 1.0
@scene
def school_books():
    desk("#a9793f","#87592a"); C=["#b5382e","#1f5f99","#dd9a22","#2e7d56","#6a3f8f"]; z=0; pg=M("#f1ead8",.8)
    for i,c in enumerate(C):
        r=random.uniform(-9,9); w,h,t=2.6-i*.08,1.85-i*.05,.3+.06*(i%3); m=M(c,.55,bump=.1,bs=60); box(-1.1,.5,z,w,h,.035,m,.01,(0,0,r)); box(-1.1,.5,z+.035,w-.1,h-.1,t-.07,pg,0,(0,0,r)); box(-1.1,.5,z+t-.035,w,h,.035,m,.01,(0,0,r)); a=math.radians(r); q=h/2; box(-1.1+q*math.sin(a),.5-q*math.cos(a),z,w,.05,t,m,.02,(0,0,r)); z+=t
    sph(-1.1,.5,z+.34,.36,M("#c02a22",.3,coat=.4),(1,1,.93)); rod((-1.1,.5,z+.6),(-1.03,.5,z+.85),.025,M("#4a3018"),8)
    paper(1.7,-.3,0,2.0,2.7,-12,13,False,n=6)
    for k,(c,a) in enumerate((("#e2b32a",28),("#2a72b5",50))):
        x,y=1.5+k*.5,-.7+k*.3; d=Vector((math.cos(math.radians(a)),math.sin(math.radians(a)),0)); p=Vector((x,y,.14)); rod(p,p+d*1.7,.06,M(c,.4),6); rod(p+d*1.7,p+d*1.85,.062,M("#d98a8a",.6)); q=cyl(0,0,0,.06,.2,M("#e8cfa0",.7),r2=.012); q.rotation_mode="QUATERNION"; q.rotation_quaternion=(-d).to_track_quat("Z","Y"); q.location=p-d*.1
    cam((.45,-7.6,3.9),(.3,.1,.95),44,4); return .1
@scene
def candle_chart():
    plain("#1a2230",.6); flat(M("#20262f",.4),60); box(0,7,-1,60,.2,20,M("#2b3440",.9),0); lamp(-5,-3,6,500,3,"#ffe9cf"); lamp(5,1,5,250,3,"#a9c8ff"); al=M("#9da3aa",.3,.9)
    box(0,-.6,0,5.4,3.5,.14,al,.06); k=M("#1a1c20",.6)
    for r in range(5):
        for c in range(13): box(-2.1+c*.35,.65-r*.36,.14,.3,.3,.03,k,.02)
    box(0,-1.65,.135,1.7,.95,.012,M("#8b9198",.35,.8),.01); t=12; scr=lambda u,v:(u,1.2+v*math.sin(math.radians(t))+.0,.2+v*math.cos(math.radians(t))); box(0,1.2+1.75*math.sin(math.radians(t))+.06,.2+0,5.4,.1,3.5,al,.05,(-t,0,0)); 
    def bar(u,v,w,h,c,d=.012,e=2.4): x,y,z=scr(u,v+h/2); box(x,y-.0-d,z-h/2,w,.012,h,M(c,.5,emit=e),0,(-t,0,0))
    bar(0,.12,5.1,3.25,"#07101c",.0,.6)
    for i in range(1,6): bar(0,.12+i*.54,5.0,.008,"#2a3a50",.014,1)
    p=2.6; random.seed(12)
    for i in range(24):
        q=p+random.uniform(-.24,.16)-(.0 if i<8 else .02); q=max(.45,min(3.0,q)); lo,hi=min(p,q),max(p,q); c="#2fc26e" if q>p else "#ef4438"; u=-2.35+i*.2; bar(u,lo,.12,max(.03,hi-lo),c,.02); bar(u,lo-random.uniform(.03,.12),.018,hi-lo+random.uniform(.1,.22),c,.018); p=q
    g=GOLD()
    for i in range(6): coin(3.35+random.uniform(-.02,.02),-1.0,i*.06,g,.36)
    coin(2.95,-1.75,0,g,.36); cam((.5,-7.0,2.7),(.15,.6,1.55),42,5); return .5
@scene
def radio():
    desk("#7a4d2b","#55321a"); w=M("#7a4122",.3,c2="#54290f",ns=2,bump=.1,bs=8,wood=True,coat=.6); box(0,.2,.12,4.6,1.7,2.7,w,.22); 
    for x in(-1.8,1.8): box(x,.2,0,.4,1.2,.14,M("#2a1a10",.6),.02)
    cl=M("#c9ad79",.9,c2="#b3955f",ns=60,bump=.6,bs=90); box(-.85,-.7,.55,2.4,.1,1.9,cl,.05); br=BRASS()
    for i in range(7): box(-1.9+i*.35,-.77,.5,.05,.06,2.0,br,.01)
    box(1.35,-.7,1.35,1.45,.1,1.1,M("#f3dfae",.5,emit=.7),.04); 
    for i in range(12): box(.75+i*.11,-.76,1.75,.018,.02,.3 if i%3==0 else .18,M("#5b3416",.8),0)
    box(1.55,-.77,1.45,.03,.02,.85,M("#c62a1c",.4),0)
    for x in(.95,1.75): cyl(x,-.82,.62,.24,.24,M("#2f1a0e",.3,coat=.6),.03,(90,0,0)); cyl(x,-.95,.74,.17,.03,br,rot=(90,0,0))
    rod((-1.9,.6,2.8),(-3.0,.7,4.6),.025,STEEL()); lathe([(0,0),(.35,0),(.42,.6),(.4,.6),(.33,.05),(0,.05)],3.15,-.4,0,M("#f2efe8",.25,coat=.5)); cyl(3.15,-.4,.5,.385,.02,M("#7a4520",.1)); lathe([(0,0),(.6,.02),(.7,.07),(0,.04)],3.15,-.4,-.0,M("#f2efe8",.25))
    cam((.9,-9.6,3.2),(.25,0,1.65),44,5); return .1
@scene
def tiles():
    plain("#dfe6ec",.6); flat(M("#a9a399",.6,c2="#979188",ns=1,bump=.1,bs=20),80); box(0,8,0,40,.2,8,M("#c9c3b8",.9),0); lamp(-5,-2,7,900,4,"#fff1dd"); lamp(6,0,5,350,4,"#dbe8ff"); C=[("#e9e2d3","#cfc3ab"),("#b7583a","#96432a"),("#3d6f86","#2e586d"),("#ece9e3","#a9a7a3"),("#7d8f6a","#64764f")]
    for k,(a,b) in enumerate(C):
        m=M(a,.12,c2=b,ns=1.2,coat=.6); x=-3.3+k*1.65
        for i in range(5+(k*3)%6): box(x+random.uniform(-.02,.02),.6+random.uniform(-.02,.02),i*.115,1.45,1.45,.1,m,.012,(0,0,random.uniform(-1.5,1.5)))
    for k,(a,b) in enumerate(C[:4]): box(-2.6+k*1.75,3.2,.02,1.7,.1,1.7,M(a,.1,c2=b,ns=1.5,coat=.6),.012,(-14,0,0)); 
    for i in range(5):
        for j in range(2): box(-2.2+i*1.12+.1,-1.6+j*1.12-.3,.0,1.08,1.08,.05,M(C[(i+j*2)%5][0],.1,c2=C[(i+j*2)%5][1],ns=1.4,coat=.6),.01)
    cam((.7,-7.0,3.5),(.1,.4,.6),42); return .1
@scene
def shopping_bags():
    plain("#1d1430",.5); flat(M("#2a1c3a",.12,bump=.02,bs=3),60); lamp(-4,-4,6,800,3,"#fff0dc"); lamp(5,-1,5,350,3,"#d0b4ff"); random.seed(2)
    for i in range(70): x,z,y=random.uniform(-11,11),random.uniform(.2,7.5),random.uniform(9,15); bulb if 0 else sph(x,y,z,random.uniform(.05,.11),M(random.choice(["#ffb347","#ff5f6d","#ffd86b","#6fc3ff"]),.5,emit=22),seg=12)
    C=[("#d62f3e",-2.2,.2,1.5,2.1,8),("#f2b824",-.75,-.35,1.2,1.6,-6),("#1f8a8a",.75,.3,1.6,2.4,4),("#e8e2d6",2.1,-.45,1.15,1.45,-12),("#7c3aa6",3.1,.5,1.3,1.9,10)]
    for c,x,y,w,h,r in C:
        m=M(c,.45,bump=.05,bs=20); a=math.radians(r); D=w*.45; mesh([(-w/2,-D/2,0),(w/2,-D/2,0),(w/2,D/2,0),(-w/2,D/2,0),(-w/2,-D/2,h),(w/2,-D/2,h),(w/2,D/2,h),(-w/2,D/2,h),(-w/2+.08,0,0+.3),(w/2-.08,0,.3)],[(0,1,5,4),(2,3,7,6),(0,4,7,3),(1,2,6,5),(0,3,2,1)],m,loc=(x,y,0),rot=(0,0,r)); g=GOLD(.3)
        for q in(-1,1): 
            P=[(w*.22*math.cos(t),q*D/2,h-.12+.55*math.sin(t)) for t in np.linspace(0,math.pi,14)]
            for p1,p2 in zip(P,P[1:]): f=lambda p:(x+p[0]*math.cos(a)-p[1]*math.sin(a),y+p[0]*math.sin(a)+p[1]*math.cos(a),p[2]); rod(f(p1),f(p2),.025,g,8)
        t=M("#f7f3ea",.8)
        for i in range(5): box(x+random.uniform(-w*.25,w*.25),y,h-.35,w*.4,D*.6,.55,t,.05,(random.uniform(-18,18),random.uniform(-25,25),r+random.uniform(-20,20)))
    cam((.45,-7.4,1.9),(.45,0,1.35),46,3); return .3

def puffs(c="#f6f8fb"): pass
@scene
def airplane():
    sky(14,-60,.15,.75,1.6); w=M("#f3f5f7",.25,coat=.5); b=M("#1f3f7a",.3,coat=.5); g=M("#8d949b",.35,.6)
    lathe([(0,0),(.55,.5),(1.1,1.4),(1.55,2.8),(1.75,4.4),(1.75,22),(1.5,26),(1.0,30),(.45,33),(.12,34.2),(0,34.3)],-15,0,0,w,sc=(1,1,1),rot=(0,90,0))
    for s in(-1,1):
        mesh([(-2,s*1.3,-.7),(4.5,s*1.3,-.7),(8.2,s*16,1.1),(6.4,s*16,1.1),(-2,s*1.3,-1.05),(4.5,s*1.3,-1.0),(8.2,s*16,1.02),(6.4,s*16,1.02)],[(0,1,2,3),(4,7,6,5),(0,3,7,4),(1,5,6,2),(2,6,7,3)],w)
        mesh([(6.4,s*16,1.05),(8.2,s*16,1.05),(8.9,s*16.4,2.7),(8.1,s*16.4,2.7)],[(0,1,2,3)],b); mesh([(14.6,s*.6,.5),(17.6,s*.5,.5),(19.2,s*6,1.0),(18,s*6,1.0)],[(0,1,2,3)],w)
        lathe([(.7,0),(.98,.3),(1.02,1.2),(.9,2.4),(.55,3.4)],-3.2,s*5.4,-1.75,w,rot=(0,90,0)); cyl(-3.05,s*5.4,-1.77,.8,.04,M("#22262b",.5),rot=(0,90,0)); box(-1,s*5.4,-1.1,2.4,.16,.9,w,.02)
    prism([(12.6,1.5),(17.8,1.0),(20.2,7.2),(18,7.2)],-.12,.24,b,.03)
    for i in range(34): sph(-9+i*.62,-1.68,.45,.13,M("#1a2430",.1),(1,.35,1.4),12)
    box(-14.0,-.0-.55,.62,.5,1.1,.42,M("#1a2430",.1),.08,(0,-30,0)); 
    k=M("#22262a",.8)
    for x,y,z in((-21,-6,1.4),(-23,-4,2.6),(-24.5,-7,.6),(-20,-3,3.6),(-26,-5,3)):
        sph(x,y,z,.16,k,(2.4,1,1),12)
        for s in(-1,1): mesh([(x-.2,y,z+.05),(x+.2,y,z+.05),(x+.15,y+s*.7,z+.45),(x+.35,y+s*1.3,z+.2)],[(0,1,2),(1,3,2)],k)
    cam((-31,-31,-6),(-3,0,.8),38); return .5
@scene
def ganga_aarti():
    lamp(-14,-10,16,5200,8,"#ffc79a",(0,16,3)); plain("#4a4a86",1.0); st=M("#a88768",.7,c2="#8f7157",ns=1,bump=.3,bs=12); 
    for i in range(9): box(-9,8+i*1.0,-.3+i*.3,34,1.05,.32,st,.03)
    sea("#152b45",.05,.9,120,600,0,.05); W=[("#c8774a",6),("#d9a566",8),("#b8895f",7),("#c9583f",9)]
    for i in range(7):
        x=-22+i*6.2; h=W[i%4][1]; box(x,20,2,5.4,4,h,M(W[i%4][0],.85,c2="#8a5a40",ns=.6),.05)
        for q in(-1.5,0,1.5): box(x+q,17.95,3.4,.8,.08,1.6,M("#ffc873",.5,emit=3),.0); box(x+q,17.95,6.2,.8,.08,1.4,M("#2a2230",.5) if i%2 else M("#ffc873",.5,emit=2),0)
    x=-3; pts=[(1.7*(1-t)**.75*(1+.05*math.sin(t*40))+.02,t*9) for t in np.linspace(0,1,50)]; lathe(pts,3,19,6.5,M("#e0b98c",.8),24); box(3,19,2,4.4,4.4,4.6,M("#d8ac7c",.8),.05); lathe([(.3,0),(.45,.2),(.15,.5),(.25,.8),(0,1.4)],3,19,15.3,GOLD()); 
    rod((3,19,16),(3,19,18.4),.05,GOLD()); mesh([(3,19,18.3),(5,19,17.7),(3,19,17.2)],[(0,1,2)],M("#ff6a1a",.7,emit=.5))
    lf=LEAF("#3f6b2c","#577f3a"); F=[MAR("#f08a12"),MAR("#f6c21f"),M("#d8325a",.7)]
    for i,(x,y,s) in enumerate(((-1.1,-3.2,1),(1.5,-2.2,.95),(.2,-.6,.8),(-2.9,-.9,.8),(3.2,.6,.7),(-1.3,1.9,.7),(1.4,3,.65),(-3.6,3.4,.6),(4.6,3.8,.6),(-.2,5.2,.5),(2.8,6,.5))):
        lathe([(0,.02),(.5,.02),(.72,.2),(.68,.2),(.48,.06),(0,.06)],x,y,.02,lf,20,(s,s,s)); diya(x,y,.09,.7*s)
        for k in range(12): a=k/12*6.283; sph(x+.5*s*math.cos(a),y+.5*s*math.sin(a),.2,.1*s,F[(i+k)%3],seg=10)
    for i in range(40): sph(random.uniform(-14,14),random.uniform(6,8),.12,.05,M("#ffb347",.5,emit=30),seg=8)
    cam((.2,-7.2,2.0),(.2,6,2.0),30); return .7
@scene
def ration_grain():
    desk("#9c7a50","#7c5d39"); j=M("#b9935f",.95,c2="#a07b4a",ns=40,bump=.9,bs=70)
    def sack(x,y,s,c,n,sc=(1,1,1)):
        lathe([(0,0),(.8,0),(1.0,.25),(1.05,.8),(.95,1.25),(.92,1.4),(1.04,1.5),(1.08,1.62),(1.0,1.68),(.88,1.52),(.85,1.35),(0,1.3)],x,y,0,j,40,(s,s,s)); P=[];V=[];F=[]
        m=M(c,.55,sss=0); sph(x,y,1.3*s,.86*s,m,(1,1,.42))
        for i in range(n):
            a=random.random()*6.28; q=.84*random.random()**.5; z=1.3+.36*math.sqrt(max(0,1-(q/.86)**2)); d=np.random.normal(size=3); d[2]*=.35; d/=np.linalg.norm(d); e=np.cross(d,[0,0,1]); e/=np.linalg.norm(e)+1e-9; f=np.cross(d,e); p=np.array([x+q*s*math.cos(a),y+q*s*math.sin(a),z*s+.01]); L,W=.05*sc[0],.018*sc[1]; k=len(V); V+=[p+d*L,p-d*L,p+e*W,p-e*W,p+f*W,p-f*W]; F+=[(k,k+2,k+4),(k,k+4,k+3),(k,k+3,k+5),(k,k+5,k+2),(k+1,k+4,k+2),(k+1,k+3,k+4),(k+1,k+5,k+3),(k+1,k+2,k+5)]
        mesh(V,F,m,True)
    sack(-1.75,.6,1.0,"#c99046",5200,(1,1.4,1)); sack(.75,.85,1.05,"#f3eee0",5200,(1,1,1)); sack(3.0,.3,.85,"#d6a32e",4200,(.75,2,1))
    lathe([(0,.02),(.5,.02),(.62,.55),(.66,.55),(.55,-.0),(0,0)],-.4,-1.3,0,STEEL()); m=M("#f3eee0",.55); sph(-.4,-1.3,.4,.58,m,(1,1,.55)); 
    V=[];F=[]
    for i in range(1500):
        a=random.random()*6.28; q=.56*random.random()**.5 if i<1200 else random.uniform(.7,1.3); z=.4+.32*math.sqrt(max(0,1-(q/.58)**2)) if i<1200 else .015; t=random.random()*3.14; d=np.array([math.cos(t),math.sin(t),0]); e=np.array([-d[1],d[0],0]); p=np.array([-.4+q*math.cos(a),-1.3+q*math.sin(a),z]); k=len(V); u=np.array([0,0,.014]); V+=[p+d*.05,p-d*.05,p+e*.014,p-e*.014,p+u,p-u]; F+=[(k,k+2,k+4),(k,k+4,k+3),(k,k+3,k+5),(k,k+5,k+2),(k+1,k+4,k+2),(k+1,k+3,k+4),(k+1,k+5,k+3),(k+1,k+2,k+5)]
    mesh(V,F,m,True); cam((.6,-6.8,3.6),(.55,.1,.75),44,4.5); return .1
@scene
def gas_flame():
    plain("#0d1018",.4); flat(M("#202226",.15,.5),60); box(0,5,-1,40,.2,10,M("#2b3036",.6),0); lamp(-5,-2,6,700,3,"#ffe7cc"); lamp(5,2,5,180,3,"#a9c4ff"); k=M("#17181a",.5,.5,bump=.1,bs=30)
    for X,Y in((0,0),(4.6,1.4),(-4.6,1.4)):
        lathe([(0,.0),(1.5,.0),(1.5,.04),(.9,.1),(.85,.42),(0,.42)],X,Y,0,k); cyl(X,Y,.42,.72,.14,BRASS(),.03); cyl(X,Y,.56,.6,.05,k,.02); fl=M("#1236ff",1,emit=2.2); f2=M("#3f8cff",1,emit=3)
        n=30
        for i in range(n):
            a=i/n*6.283; r=.76; h=.5+random.uniform(-.05,.07)
            for m,s in((fl,1),(f2,.5)): lathe([(0,0),(.05*s,.05*s),(.06*s,.13*s),(.04*s,.28*s),(.015*s,.42*s),(0,h*s)],X+r*math.cos(a),Y+r*math.sin(a),.5,m,12,rot=(0,24,math.degrees(a)))
        for i in range(4): a=i*math.pi/2+.78; d=(math.cos(a),math.sin(a)); rod((X+1.75*d[0],Y+1.75*d[1],0),(X+1.75*d[0],Y+1.75*d[1],1.12),.07,k); rod((X+1.8*d[0],Y+1.8*d[1],1.12),(X+.5*d[0],Y+.5*d[1],1.12),.075,k)
        bulb(X,Y,.9,35,"#4a80ff",.5)
    cam((1.3,-6.4,2.5),(.35,.2,.55),46,3.2); return .4
@scene
def life_ring():
    sky(10,-40,.14,.9,2); land(160,900,lambda X,Y:.5*noise2(X*.12+60,Y*.2+60,6,7)+.25*np.sin(Y*.8+noise2(X*.1+50,Y*.1+50,2,3)*2),M("#1d4a52",.05,ior=1.33,bump=.3,bs=4)); land(700,60,lambda X,Y:0*X-.4,M("#1d4a52",.1)); r=M("#e8481f",.4,coat=.3); w=M("#f5f3ee",.5)
    for i in range(8):
        a0=i*math.pi/4; V=[];F=[]; A=np.linspace(a0,a0+math.pi/4,13)
        for a in A:
            for q in range(20): b=q/20*6.283; V.append(((1.15+.3*math.cos(b))*math.cos(a),(1.15+.3*math.cos(b))*math.sin(a),.27*math.sin(b)))
        F=[(j*20+q,(j+1)*20+q,(j+1)*20+(q+1)%20,j*20+(q+1)%20) for j in range(12) for q in range(20)]; mesh(V,F,w if i%2 else r,True,(.5,0,.5),(24,-8,10))
    from mathutils import Euler
    e=Euler([math.radians(x) for x in(24,-8,10)]).to_matrix(); P=[]
    for i in range(65): a=i/64*6.283; R=1.5+.13*abs(math.sin(2*a)); P.append(e@Vector((R*math.cos(a),R*math.sin(a),0))+Vector((.5,0,.5)))
    for p,q in zip(P,P[1:]): rod(p,q,.03,M("#e9dfc4",.9),8)
    cam((-.6,-6.6,1.9),(.2,3,.6),38,5,(.5,0,.5)); return .8
@scene
def flood_street():
    plain("#a9b4bf",.85); lamp(-20,-10,30,9000,18,"#eef4ff",(0,15,0)); W=M("#77664c",.05,c2="#6a5a42",ns=.15,bump=.2,bs=2.5); land(300,500,lambda X,Y:.04*noise2(X*.7+110,Y*.7+110,4,4),W); random.seed(8)
    for s in(-1,1):
        for i in range(6):
            x=s*(8.5+random.uniform(0,1.4)); y=4+i*9; h=random.uniform(3.6,5); c=random.choice(["#d9b382","#8fb0b5","#c98268","#dcd3bd","#a7b98a"]); box(x,y,-2,6,7,h+2,M(c,.9,c2="#9a8468",ns=.8,bump=.2,bs=10),.03); t=M(random.choice(["#8d3f2b","#6f7479","#a4552f"]),.8,bump=.4,bs=20,stretch=(1,8,1)); prism([(-3.5,h),(0,h+1.7),(3.5,h)],-3.9,7.8,t,0,(x,y,0))
            for q in(-1.8,1.4): box(x-s*3.01,y+q,1.3,.06,1.2,1.3,M("#2b333a",.15),0); box(x-s*3.04,y+q,1.18,.12,1.4,.1,WHITE(),0)
    for i in range(5): y=3+i*11; rod((-4.7,y,-1),(-4.8,y+.2,6.2),.09,M("#6d5d4b",.9),10); rod((-5.5,y+.2,5.7),(-4.0,y+.2,5.7),.05,M("#6d5d4b",.9),8); [rod((-4.8+q,y+.2,5.8),(-4.8+q,y+11.2,5.8),.012,M("#222",.6),5) for q in(-.5,.5)]
    sg=M("#e8b71c",.4); rod((2.6,2.4,-.8),(2.75,2.5,1.7),.05,STEEL(.5)); box(2.75,2.44,1.2,.9,.04,.9,sg,.03,(0,45,0)); 
    br=M("#5d4128",.95,bump=.5,bs=8); rod((-3.4,-.6,.05),(.6,.8,.12),.16,br); rod((-1.2,.1,.1),(-.6,1.2,.6),.06,br); leafball(.9,1.0,.25,.6,420,.12,LEAF("#4f6b2f","#6b7a3c")); 
    for i in range(16): box(random.uniform(-3.5,4),random.uniform(-2,9),.02,random.uniform(.2,.7),.12,.05,br,0,(0,0,random.uniform(0,180)))
    cam((.5,-7.6,2.2),(-.2,8,1.7),30); return .5
@scene
def cool_water():
    plain("#cfe6f5",.8); flat(M("#e9dcc3",.35,c2="#dccba9",ns=1.5,bump=.05,bs=8,wood=True),60); box(0,9,-1,60,.2,20,M("#8fc4dd",.9),0); lamp(-5,2,7,1000,1.2,"#fff1d6"); lamp(5,-4,6,250,5); gl=M("#eef8fc",.03,alpha=.16); wa=M("#bfe3f2",.03,alpha=.3)
    lathe([(0,0),(.55,0),(.6,.04),(.72,2.1),(.68,2.1),(.56,.12),(0,.12)],-1.2,0,0,gl); lathe([(0,.13),(.555,.13),(.65,1.7),(0,1.7)],-1.2,0,0,wa); ic=M("#ffffff",.08,alpha=.5,bump=.1,bs=5)
    for i,(x,y,z) in enumerate(((-.25,.1,1.45),(.2,-.15,1.5),(.02,.25,1.2),(-.05,-.2,1.05))): box(-1.2+x,y,z,.42,.42,.42,ic,.06,(i*23,i*31,i*40))
    def slice_(x,y,z,r,rot,c,p):
        lathe([(0,0),(r,0),(r,.09),(0,.09)],x,y,z,M(c,.5),40,rot=rot)
        from mathutils import Euler; e=Euler([math.radians(q) for q in rot]).to_matrix()
        lathe([(0,0),(r*.9,0),(0,.012)],*(Vector((x,y,z))+e@Vector((0,0,.09))),M("#f7f2c4",.5),40,rot=rot)
        for i in range(9): a=i/9*6.283; b=.28; mesh([tuple(e@Vector((r*.08*math.cos(a),r*.08*math.sin(a),.104))),tuple(e@Vector((r*.82*math.cos(a-b),r*.82*math.sin(a-b),.104))),tuple(e@Vector((r*.86*math.cos(a),r*.86*math.sin(a),.104))),tuple(e@Vector((r*.82*math.cos(a+b),r*.82*math.sin(a+b),.104)))],[(0,1,2,3)],M(p,.25),loc=(x,y,z))
    slice_(.45,-1.0,0,.5,(0,0,10),"#e9c21c","#f2d64a"); slice_(-.55,-.1,2.02,.45,(70,18,25),"#e9c21c","#f2d64a"); sph(1.0,.35,.5,.5,M("#efca22",.4,bump=.35,bs=50),(1.22,1,1))
    lathe([(0,1.0),(.6,.98),(.82,.85),(.9,.3),(.92,.18),(1.9,.0),(2.0,.05),(1.9,-.03),(.9,.1)],3.0,1.0,.05,M("#d9bb82",.85,c2="#c6a466",ns=30,bump=.7,bs=70)); lathe([(.905,.18),(.93,.18),(.905,.42),(.88,.42)],3.0,1.0,.06,M("#2f6f8f",.7))
    for i in range(60): a=random.uniform(-2.8,-.3); h=random.uniform(.2,1.9); sph(-1.2+(.61+.057*h)*math.cos(a),(.61+.057*h)*math.sin(a),h,random.uniform(.012,.035),wa,(1,1,1.2),10)
    cam((.55,-7.2,2.6),(.55,0,.95),46,4); return -.2
@scene
def auv():
    plain("#0b5673",.55); lamp(0,6,22,14000,16,"#8fe4ff",(0,4,0)); lamp(-10,-8,10,1500,6,"#bdeeff"); land(160,400,lambda X,Y:.9*noise2(X*.06+60,Y*.06+60,5,3)+.05*np.sin(Y*3+X*.4)-4.2,M("#6c9088",.95,c2="#4f746f",ns=.5,bump=.4,bs=10)); y=M("#f2b31b",.3,coat=.5); k=M("#22262b",.4,.3); w=M("#f1f1ec",.35)
    lathe([(0,0),(.35,.08),(.68,.35),(.85,.8),(.9,1.3),(.9,7.2),(.78,8.1),(.5,9),(.3,9.5),(.28,9.7),(0,9.7)],-5,0,.6,y,rot=(0,90,0)); lathe([(.905,0),(.915,.02),(.915,.35),(.905,.37)],-3.2,0,.6,k,rot=(0,90,0)); lathe([(.905,0),(.915,.02),(.915,1.2),(.905,1.22)],-.6,0,.6,w,rot=(0,90,0)); sph(-4.93,0,.6,.3,M("#0c1a22",.05),(.5,1,1))
    for a in(0,90,180,270): mesh([(3.0,.06,.7),(4.0,.06,.4),(4.2,.06,1.6),(3.6,.06,1.7),(3.0,-.06,.7),(4.0,-.06,.4),(4.2,-.06,1.6),(3.6,-.06,1.7)],[(0,1,2,3),(4,7,6,5),(0,3,7,4),(2,1,5,6),(3,2,6,7)],k,loc=(0,0,.6),rot=(a+45,0,0))
    for i in range(3): a=i*2.09; rod((4.8,0,.6),(4.85,.55*math.cos(a),.6+.55*math.sin(a)),.07,BRASS())
    box(-1.8,0,1.4,1.3,.14,.7,k,.05); rod((-1.6,0,2),(-1.6,0,2.8),.025,k); 
    m=M("#dff8ff",.0,emit=.5)
    for i in range(130): sph(random.uniform(-9,9),random.uniform(-5,9),random.uniform(-3.4,6),random.uniform(.01,.035),m,seg=8)
    for i,(x,yy) in enumerate(((-7,7),(6,9),(2,3.5),(-3,11),(8,3))): rock(x,yy,-4,random.uniform(.6,1.6),M("#51706b",.95,c2="#3c5753",bump=.6,bs=5),i)
    fogw=bpy.context.scene.world; f=M("#0d6a8a",1); 
    m=bpy.data.materials.new("v"); m.use_nodes=True; N=m.node_tree.nodes; N.clear(); o=N.new("ShaderNodeOutputMaterial"); v=N.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value=.028; v.inputs["Color"].default_value=lin("#7fd0e6"); m.node_tree.links.new(v.outputs[0],o.inputs["Volume"]); box(0,10,-6,70,70,20,m,0)
    cam((-7.0,-9.5,1.5),(-.3,1,.2),38); return .7
@scene
def podium():
    plain("#241a22",.5); flat(M("#5a2323",.9,bump=.4,bs=60),80); 
    for i in range(46): cyl(-11.5+i*.5,7+.12*(i%2),0,.33,9,M("#2c4d7c" ,.7),n=20)
    lamp(-5,-6,8,1300,2.5,"#fff0dc",(0,0,2)); lamp(5,-5,8,700,2.5,"#dbe6ff",(0,0,2)); w=M("#7a4726",.3,c2="#572f16",ns=2,wood=True,bump=.05,bs=8,coat=.5); prism([(-1.05,0),(1.05,0),(1.3,2.9),(-1.3,2.9)],-.55,1.1,w,.04); box(0,.0,2.9,3.0,1.6,.12,w,.04,(14,0,0)); box(0,0,0,2.7,1.5,.15,w,.04); tor(0,-.62,1.6,.5,.04,BRASS(),(94,0,0)); k=M("#1a1b1e",.5); gr=M("#33363b",.6,.6,bump=.9,bs=90)
    for i,x in enumerate((-.75,-.38,0,.38,.75)): z=3.65+.12*(2-abs(i-2)); rod((x*1.1,.3,2.95),(x,-.15,z),.03,k); q=(x*.98,-.42,z+.1); rod((x,-.15,z),q,.075,k); sph(*q,.13,[gr,M("#b3261e",.95),gr,M("#2462a8",.95),gr][i],(1,1.1,1),24)
    fl=[MAR("#f08a12"),MAR("#f6c21f"),M("#f2ede4",.7)]
    for s in(-1,1):
        lathe([(0,0),(.35,0),(.5,.4),(.4,.8),(.5,.95),(.47,.95),(0,.7)],s*3.1,.6,0,BRASS()); leafball(s*3.1,.6,1.35,.7,500,.16,LEAF())
        for i in range(34): d=np.random.normal(size=3); d[1]=-abs(d[1]); d/=np.linalg.norm(d); sph(s*3.1+.68*d[0],.6+.68*d[1],1.4+.6*d[2],.13,fl[i%3],seg=12)
    cam((.9,-8.2,3.3),(.05,0,2.15),42,4.5); return .3
@scene
def space_capsule():
    sky(24,120,.12,.45); land(160,800,lambda X,Y:.32*noise2(X*.16+60,Y*.26+60,6,7),M("#0f4660",.05,ior=1.33,bump=.3,bs=4)); land(900,40,lambda X,Y:0*X-.3,M("#0f4660",.1)); b=M("#8c7a66",.6,c2="#3b322b",ns=1.4,bump=.3,bs=7); w=M("#e9e6de",.55,c2="#a99a86",ns=1.1,bump=.1,bs=9)
    lathe([(0,-.7),(1.2,-.62),(2.0,-.3),(2.25,.1),(2.2,.35)],0,0,.2,b); lathe([(2.2,.35),(2.1,.55),(1.05,2.75),(.95,2.95),(0,2.98)],0,0,.2,w); cyl(0,0,3.1,.72,.35,M("#4a4e52",.4,.6),.03); 
    for a in(-120,-62,-15): r=math.radians(a); q=1.62; tor(q*math.cos(r),q*math.sin(r),1.75,.25,.05,STEEL(),(64,0,a+90)); sph(q*math.cos(r),q*math.sin(r),1.75,.24,M("#0d1720",.05),(1,1,1),24)
    o=M("#ee6a1a",.5,bump=.1,bs=6,coat=.2)
    for i in range(5):
        a=i/5*6.283+.35; sph(.95*math.cos(a),.95*math.sin(a),3.95,.74,o,(1,1,1.06)); rod((.6*math.cos(a),.6*math.sin(a),3.3),(.8*math.cos(a),.8*math.sin(a),3.6),.04,M("#ddd"))
    tor(0,0,.62,2.35,.24,o); cam((5.6,-12.2,3.0),(.1,0,2.0),42); return .1
@scene
def clapper():
    desk("#3a2a22","#251a15"); k=M("#141518",.5); w=M("#f2f0ea",.6); R=8; a0=math.radians(R)
    box(-.6,.2,.02,3.6,2.5,.14,k,.03,(0,0,R)); L=lambda u,v:(-.6+u*math.cos(a0)-v*math.sin(a0),.2+u*math.sin(a0)+v*math.cos(a0))
    for v in(-.35,.25): box(*L(0,v),.16,3.3,.022,.004,w,0,(0,0,R))
    for u in(-.55,.55): box(*L(u,-.65),.16,.022,.6,.004,w,0,(0,0,R))
    for q,(rot,cv) in enumerate(((R,1.15),(R+15,1.66))):
        a=math.radians(rot); cx,cy=L(-1.75,1.2 if q==0 else 1.32); c=(cx+1.78*math.cos(a),cy+1.78*math.sin(a)); box(*c,.02 if q==0 else .06,3.6,.36,.16,k,.02,(0,0,rot))
        for i in range(6): u=-1.5+i*.6; p=.0; z=.182 if q==0 else .222; co=[(-.12,-.17),(.18,-.17),(.0,.17),(-.3,.17)] if q==0 else [(-.3,-.17),(0,-.17),(.18,.17),(-.12,.17)]; mesh([(c[0]+(u+e)*math.cos(a)-f*math.sin(a),c[1]+(u+e)*math.sin(a)+f*math.cos(a),z) for e,f in co],[(0,1,2,3)],w)
    s=M("#c9ccd0",.25,1); x,y=2.35,-.35
    for z in(.0,.4): lathe([(.0,0),(1.05,0),(1.05,.04),(0,.04)],x,y,z,s)
    cyl(x,y,.04,.85,.36,M("#2a1a14",.25,coat=.6)); cyl(x,y,.445,.2,.01,k)
    for i in range(5): a=i/5*6.283; cyl(x+.62*math.cos(a),y+.62*math.sin(a),.443,.24,.006,k); 
    P=[(x-1.0+.0,y-.3),(1.0,-1.35),(.0,-1.75),(-1.2,-1.65),(-2.6,-1.95)]
    for i in range(300): sph(random.uniform(-3.4,3.6),random.uniform(1.6,3.2),.08,.05,w,seg=6) if 0 else None
    pc=M("#fbf3dc",.7,c2="#f0d98f",ns=6)
    for i in range(70): px,py=random.gauss(1.0,.75),random.gauss(-1.85,.22); [sph(px+random.uniform(-.07,.07),py+random.uniform(-.07,.07),.08+random.uniform(0,.08),.075,pc,seg=10) for _ in range(4)]
    cam((.45,-5.6,4.4),(.35,-.05,0),46,3.6); return .5
@scene
def chip_board():
    plain("#0c1420",.5); flat(M("#0f4a35",.35,c2="#0c3f2d",ns=3),60); lamp(-4,-3,5,420,2,"#fff2dd"); lamp(4,3,5,420,2,"#9fd0ff"); g=GOLD(.3); random.seed(6); tr=M("#2f8a63",.3,.3)
    box(0,0,.02,2.7,2.7,.12,M("#0c3b5a",.4),.02); box(0,0,.14,1.9,1.9,.13,M("#1b1d21",.35,.2,bump=.05,bs=50),.03); 
    for i in range(24):
        v=-1.2+i*.1043
        for s in(-1,1): box(s*1.33,v,.142,.12,.055,.01,g,0); box(v,s*1.33,.142,.055,.12,.01,g,0)
    for i in range(24):
        v=-1.2+i*.1043
        for s in(-1,1):
            L=random.uniform(.6,3.5); w=.028; d=random.uniform(.4,1.5)*np.sign(v if abs(v)>.05 else 1)
            for sw in(0,1):
                P=[(s*1.4,v),(s*(1.4+L),v),(s*(1.4+L+abs(d)),v+d),(s*(1.4+L+abs(d)+2.5),v+d)]; P=[(p[1],p[0]) if sw else p for p in P]
                for p,q in zip(P,P[1:]): rod((*p,.002),(*q,.002),w*.6,tr,6)
                sph(*P[-1],.0,.06,g,(1,1,.3),12)
    for i in range(46):
        x,y=random.uniform(-6,6),random.uniform(-3.5,6)
        if max(abs(x),abs(y))<1.9: continue
        t=i%4; rr=random.choice((0,90))
        if t<2: box(x,y,.01,.34,.18,.12,M("#b89a72" if t else "#22252a",.5),.01,(0,0,rr)); [box(x+(q*.17 if rr==0 else 0),y+(0 if rr==0 else q*.17),.01,.08 if rr==0 else .19,.19 if rr==0 else .08,.125,STEEL(),.01) for q in(-1,1)]
        elif t==2: cyl(x,y,.01,.17,.36,M("#c5c9ce",.25,.9),.02); cyl(x,y,.371,.1,.004,M("#24282d",.5))
        else: box(x,y,.03,.7,.5,.14,M("#1b1d21",.5),.02); [box(x-.28+q*.14,y+s*.29,.02,.05,.14,.06,STEEL(),0) for q in range(5) for s in(-1,1)]
    text("MEMORY",0,.1,.271,.32,M("#cfd6dd",.6),(0,0,0),.001); text("OTP",0,-.3,.271,.2,M("#cfd6dd",.6),(0,0,0),.001); cam((1.5,-4.4,2.9),(.05,0,.1),50,2.4); return .4
@scene
def passport_globe():
    desk(); 
    P=lambda x,y,z,r,c: (box(x,y,z,1.75,2.45,.12,M(c,.6,bump=.15,bs=80),.035,(0,0,r)),)
    P(-1.35,.1,.0,14,"#1b2c56"); g=GOLD(.35); a=math.radians(14); L=lambda u,v:(-1.35+u*math.cos(a)-v*math.sin(a),.1+u*math.sin(a)+v*math.cos(a)); tor(*L(0,.1),.122,.38,.018,g,sc=(1,1,.2)); [rod((*L(.0,.1),.122),(*L(.36*math.cos(t),.1+.36*math.sin(t)),.122),.007,g,6) for t in np.linspace(0,6.283,17)]; text("PASSPORT",*L(0,-.75),.122,.22,g,(0,0,14),.003)
    box(.65,-1.05,.0,1.7,1.07,.035,M("#0f6a56",.3,coat=.6),.02,(0,0,-10)); b=math.radians(-10); K=lambda u,v:(.65+u*math.cos(b)-v*math.sin(b),-1.05+u*math.sin(b)+v*math.cos(b)); box(*K(-.52,.12),.034,.26,.2,.006,g,.01,(0,0,-10)); text("NRG",*K(.25,.15),.036,.32,M("#f4ecd4",.5),(0,0,-10),.002); [box(*K(.15,-.18-i*.13),.034,1.0-i*.3,.035,.004,M("#cfe6dc",.5),0,(0,0,-10)) for i in range(2)]
    X,Y,Z=2.1,1.2,1.35; m=M("#1c6f9f",.25,c2="#6f9a4a",ns=1.35,coat=.5); N=m.node_tree.nodes; q=[n for n in N if n.type=="VALTORGB"][0]; q.color_ramp.elements[0].position=.52; q.color_ramp.elements[1].position=.54; sph(X,Y,Z,1.0,m,seg=96); tor(X,Y,Z,1.14,.035,BRASS(),(90,0,20)); lathe([(0,0),(.75,0),(.7,.08),(.15,.14),(.08,.22),(0,.24)],X,Y,0,BRASS()); 
    cam((.35,-8.0,3.9),(.4,.1,.85),45,5); return .1
@scene
def green_signal():
    plain("#1c2744",.7); random.seed(3); flat(M("#3b3a36",.95),500,-.5); b=M("#5f5a54",.95,bump=1,bs=14); prism([(-2.1,-.5),(2.1,-.5),(1.5,-.05),(-1.5,-.05)],-10,300,b,0,(-2.4,0,0)); st=STEEL(.2)
    for i in range(110): box(-2.4,-9+i*.62,-.12,2.6,.26,.16,M("#77736c",.9) if i==0 else MS,.01) if 0 else None
    c=M("#77736c",.9); [box(-2.4,-9+i*.62,-.12,2.6,.26,.16,c,.01) for i in range(110)]; [box(-2.4+s,130,.04,.1,290,.17,st,0) for s in(-.8,.8)]
    k=M("#17191c",.5); rod((1.3,3,-.5),(1.3,3,5.6),.11,M("#8c9298",.5,.6)); box(1.3,2.85,3.0,.95,.4,2.7,k,.12); 
    for z,cc,e in((3.5,"#19e06a",30),(4.3,"#3a2a10",0),(5.1,"#3a1010",0)):
        cyl(1.3,2.62,z-.02,.29,.05,M(cc,.15,emit=e),rot=(90,0,0)); 
        V=[];n=20
        for i in range(n+1): a=math.pi*i/n; V+=[(1.3+.36*math.cos(a),2.66,z+.36*math.sin(a)),(1.3+.36*math.cos(a),2.2-.12*math.sin(a),z+.36*math.sin(a))]
        mesh(V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],k,True)
    bulb(1.3,2.2,3.5,45,"#28ff7e",.25); 
    w=M("#e9edf2",.25,coat=.5); bl=M("#1f55a5",.25,coat=.5); T=(-2.4,30)
    lathe([(1.55,0),(1.6,.8),(1.6,60)],T[0],T[1]+1.4,1.9,w,48,(1,1.15,1),(-90,0,0)); sph(T[0],T[1]+1.6,1.9,1.6,w,(1,1.9,1.15)); box(T[0],T[1]-.75,2.25,1.7,1.4,.75,M("#0b1016",.1),.3,(-24,0,0)); box(T[0],T[1]+2.2,.35,3.05,5,.8,bl,.3)
    for s in(-.8,.8): sph(T[0]+s,T[1]-.8,1.15,.16,M("#fff3cf",.3,emit=60)); bulb(T[0]+s,T[1]-1.6,1.2,500,"#ffe9b8",.2)
    lamp(-9,-6,12,900,5,"#9db6ee",(0,8,1)); cam((-.7,-5.6,1.9),(-.5,8,2.35),34,5,(1.3,2.7,3.5)); return 1.5
@scene
def house_model():
    desk("#b98d5a","#94683a"); w=M("#f0e4cc",.8,bump=.15,bs=25); t=M("#b5522f",.7,bump=.5,bs=25,stretch=(1,6,1)); paper(.2,.5,0,5.6,3.6,5,0,False); ln=M("#3a6ea5",.7)
    for u in(-2.3,-1.2,.2,1.4,2.5): box(.2+u,.5,.012,.02,3.3,.003,ln,0,(0,0,5))
    for v in(-1.4,-.4,.7,1.5): box(.2,.5+v,.012,5.2,.02,.003,ln,0,(0,0,5))
    def house(x,y,s,r):
        a=math.radians(r); box(x,y,.015,1.8*s,1.4*s,1.0*s,w,.01,(0,0,r)); prism([(-1.05*s,.98*s),(0,1.7*s),(1.05*s,.98*s)],-.85*s,1.7*s,t,.01,(x,y,.015),(0,0,r)); L=lambda u,v:(x+u*s*math.cos(a)-v*s*math.sin(a),y+u*s*math.sin(a)+v*s*math.cos(a)); box(*L(0,-.71),.015,.36*s,.04,.66*s,wood("#5b3418","#3a1f0c"),.0,(0,0,r)); [box(*L(q,-.71),.015+.4*s,.32*s,.04,.32*s,M("#2f6f8d",.15),0,(0,0,r)) for q in(-.55,.55)]
    house(-.9,.6,1.0,8); house(1.35,1.15,.72,-6); sph(2.35,.55,.4,.36,LEAF(),seg=20); sph(-2.3,1.2,.35,.32,LEAF(),seg=20); rod((2.35,.55,0),(2.35,.55,.2),.05,wood()); rod((-2.3,1.2,0),(-2.3,1.2,.2),.05,wood())
    g=GOLD(.28); [coin(2.5+random.uniform(-.02,.02),-1.0,i*.06,g,.32) for i in range(8)]; [coin(1.8+random.uniform(-.02,.02),-1.3,i*.06,g,.32) for i in range(4)]
    b=BRASS(); tor(-.7,-1.35,.05,.24,.05,b,sc=(1.2,1,1)); rod((-.42,-1.35,.05),(.75,-1.45,.05),.05,b); [box(.55+q*.16,-1.56,.02,.09,.24,.06,b,.005) for q in(0,1)]
    cam((.35,-6.3,3.2),(.15,.0,.5),46,4); return .1
@scene
def league_trophy():
    plain("#0a1226",.5); flat(M("#3b6a2a",.9,c2="#467a31",ns=.6),300); blades(area(-6,6,-4,9),45000,.09,.006,LEAF("#3d6b26","#6d9a3b")); g=GOLD(.15); 
    lathe([(0,0),(.7,0),(.72,.25),(.55,.3),(.5,.42),(.2,.55),(.12,.9),(.2,1.1),(.5,1.25),(.75,1.75),(.8,2.35),(.86,2.4),(.8,2.42),(.72,2.3),(.6,1.6),(0,1.35)],.2,0,.05,g); [tor(.2+s*.92,0,1.95,.3,.045,g,(90,0,0),(1,1.35,1)) for s in(-1,1)]; ball(.2,0,2.72,.5,(35,20,10)); ball(1.75,-.7,.34,.34)
    w=M("#d9b98a",.45,c2="#c39e69",ns=3,stretch=(14,14,1)); 
    for i in(-1,0,1): cyl(-2.0+i*.34,1.6,0,.065,3.0,w,.02)
    [rod((-2.0+i*.34-.15,1.6,3.05),(-2.0+i*.34+.15,1.6,3.05),.045,w) for i in(-.5,.5)]
    s=M("#6d747c",.5,.5); L=M("#f4f8ff",.5,emit=40)
    for x in(-26,-9,10,27):
        rod((x,62,0),(x,62,20),.4,s); box(x,61.6,20,7,.4,4,s); [box(x-2.7+i*1.08,61.3,20.5+j*1.0,.75,.1,.65,L,.0) for i in range(6) for j in range(3)]
    lathe([(48,0),(48,2),(66,12),(66,14)],0,12,0,M("#22304a",.9,c2="#4a5a78",ns=.9),96); lamp(-5,-4,7,900,2,"#fff4e2",(0,0,1.5)); lamp(6,5,8,1100,2,"#cfe0ff",(0,0,1.5)); cam((.1,-7.6,1.5),(0,3,2.35),38,4,(.2,0,1.7)); return .3

@scene
def gst():
    desk(); w=wood("#5b2f17","#34190b")
    paper(-1.2,.4,0,2.4,3.2,8,16,n=8); paper(1.9,1.5,0,2.3,3.1,-14,16,n=5)
    cyl(.9,-.3,0,.75,.28,w,.05); 
    rod((.35,-.35,.62),(1.5,-.2,.62),.36,w,48); 
    for x in(.42,1.42): rod((x-.04,-.345+.13*(x-.35),.62),(x+.04,-.335+.13*(x-.35),.62),.385,BRASS(),48)
    rod((.95,-.3,.62),(2.9,-2.0,.16),.085,w)
    g=GOLD(.3)
    for i in range(7): coin(-2.7+random.uniform(-.03,.03),-.9+random.uniform(-.03,.03),i*.055,g,.33)
    for i in range(4): coin(-2.0+random.uniform(-.03,.03),-1.3,i*.055,g,.33)
    coin(-1.35,-1.55,0,g,.33); text("GST",-1.25,.75,.115,.62,M("#1d3a7a",.6),(0,0,8),.004)
    cam((-.3,-6.6,4.1),(0,.1,.25),50,2.8,(0,-.6,.3))
@scene
def modhera():
    st=M("#b98b56",.9,c2="#94683c",ns=1.2,bump=.5,bs=9)
    sky(9,-38,.13,.55,2.2)
    n=9
    for i in range(n):
        d=7+i*1.1; z=-3.2+i*.42
        for y,s in((d,1),):
            box(0,y+6,z-1,60,12,1.42,st,.02)
        for sx in(-1,1): box(sx*(d+13),0,z-1,26,60,1.42,st,.02)
    # small stepped pyramids on the far side
    for r,k in((0,0),(1,.5),(2,0)):
        for c in range(-3,4):
            x=(c+k)*4.1; yb=7+r*3.3; zb=-3.2+r*1.26
            for q in range(5): box(x,yb-.05+q*.16,zb+q*.25-.02,2.6-q*.5,1.5,.27,st,.015)
            box(x,yb+.55,zb+1.2,.62,.5,.75,st,.02); cyl(x,yb+.55,zb+1.95,.42,.45,st,r2=.05,n=4,rot=(0,0,45)); box(x,yb+.28,zb+1.28,.3,.1,.5,M("#2a1a10",.9),0)
    sea("#1c4038",.012,1.3,40,300,-2.9,.03)
    # pillared hall
    bz=.55; Y=20
    box(0,Y+4,bz-.3,17,12,1.1,st,.03)
    for x in np.linspace(-7,7,8):
        for y in(Y-1,Y+2):
            lathe([(.5,0),(.5,.35),(.32,.45),(.3,1.2),(.4,1.3),(.4,1.5),(.27,1.6),(.25,2.5),(.42,2.7),(.52,2.95),(.52,3.1)],x,y,bz+.8,st,8)
    box(0,Y+3,bz+3.9,16.6,10,.5,st,.05)
    for i in range(9): box(0,Y+3,bz+4.4+i*.36,15.2-i*1.55,9-i*.9,.36,st,.06)
    lathe([(.6,0),(.75,.2),(.5,.4),(.3,.5),(.35,.7),(.1,.9),(0,1.2)],0,Y+3,bz+7.6,st)
    for s in(-1,1):
        for x in(12.5,):
            lathe([(.5,0),(.5,.35),(.32,.45),(.3,2.2),(.45,2.5)],s*x,Y-3,bz,st,8); lathe([(.5,0),(.5,.35),(.32,.45),(.3,2.2),(.45,2.5)],s*(x+2.2),Y-3,bz,st,8); box(s*(x+1.1),Y-3,bz+2.5,3.1,.9,.4,st,.04)
    cam((0,-14,1.9),(0,12,1.9),34); return 1.1
@scene
def qld_heat():
    sky(48,-35,.12,.25,.8)
    sd=M("#e3c798",.95,c2="#d2b07c",ns=.8,bump=.4,bs=30)
    land(120,400,lambda X,Y:-.045*(Y-6)+.12*noise2(X*.5+50,Y*.5+50,4,2),sd)
    sea("#0f7f8f",.16,.5,400,500,-1.1).location=(0,205,-.95)
    w=M("#ffffff",.8); rd=M("#e2572b",.75); wt=M("#f6f1e6",.75)
    rod((-2.2,3,-.3),(-1.7,3.2,3.1),.035,w)
    n=16
    for i in range(n):
        a,b=2*math.pi*i/n,2*math.pi*(i+1)/n; V=[];R=[(0,.75),(.8,.62),(1.5,.32),(1.95,0)]
        V=[(r*math.cos(t),r*math.sin(t),h) for r,h in R for t in(a,b)]
        mesh(V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(3)],rd if i%2 else wt,loc=(-1.72,3.2,2.45),rot=(0,9,0))
    box(-1.0,2.2,.3,1.1,2.3,.03,M("#1f6f9f",.9,bump=.3,bs=60),.01,(-3,0,12))
    lathe([(0,0),(.16,.0),(.17,.05),(.17,.55),(.12,.68),(.06,.76),(.06,.86),(0,.86)],1.0,.9,.16,M("#cfeef5",.03,trans=1,ior=1.33)); cyl(1.0,.9,1.0,.075,.09,M("#1a7fc4",.4))
    # sun hat
    lathe([(0,.32),(.18,.31),(.24,.25),(.26,.05),(.55,.0),(.62,.02),(.55,-.02),(.26,.02)],2.0,1.6,.2,M("#d9b877",.85,c2="#c29c58",ns=20,bump=.6,bs=60))
    cam((.1,-4.4,1.6),(0,5,1.35),30)
@scene
def water_award():
    plain("#223040",.5); flat(M("#1b2a38",.12,bump=.02,bs=2),60); lamp(-5,-3,7,900,3,"#fff0d8"); lamp(6,2,5,500,4,"#bcdcff"); lamp(0,7,4,500,5,"#5aa7e0"); box(0,10,-1,60,.2,20,M('#2f5b78',.8),0); lamp(0,-8,6,900,5,'#fff4e4',(0,0,2))
    g=GOLD(.16)
    lathe([(0,0),(.95,0),(1,.08),(1,.4),(.92,.46),(0,.46)],0,0,0,M("#20140c",.25,coat=1)); box(0,-1.0,.13,.9,.04,.22,g,.01)
    lathe([(0,0),(.62,0),(.66,.06),(.4,.14),(.16,.3),(.12,.6),(.2,.8),(.14,.95),(.3,1.15),(.72,1.5),(.95,2.1),(1.0,2.6),(1.06,2.66),(1.0,2.7),(.94,2.6),(.88,2.1),(.65,1.6),(0,1.3)],0,0,.46,g)
    for s in(-1,1): tor(s*1.05,0,2.45,.42,.06,g,(90,0,0),(1,1.25,1))
    dr=M("#d8f1ff",.01,trans=1,ior=1.33)
    t=np.linspace(0,1,40); lathe([(max(0,.62*math.sin(math.pi*u)*(1-u)**.55*1.35),u*2.0) for u in t],0,0,3.0,dr)
    lathe([(0,0),(.42,0),(.5,1.45),(.47,1.45),(.4,.06),(0,.06)],2.4,-.5,0,M("#e4f4fc",.03,alpha=.2)); lathe([(0,.07),(.395,.07),(.448,1.05),(0,1.05)],2.4,-.5,0,M("#8fcdec",.03,alpha=.45))
    for i in range(26): sph(random.uniform(-3.4,3.4),random.uniform(-2.4,.6),.02,random.uniform(.03,.12),dr,(1,1,.45),24)
    cam((.3,-13.5,3.2),(.6,0,2.45),50,6); return .9
@scene
def coins_up():
    plain("#cfe0ea",.5); flat(M("#1f3b4d",.15,bump=.02,bs=3),60); box(0,9,-1,60,.2,20,M("#2c5a72",.9),0); lamp(-5,-4,7,900,3,"#fff2dd"); lamp(6,3,5,500,4,"#cfe6ff")
    g=GOLD(.25); s=STEEL(.25); H=[5,8,7,12,15,14,20]
    for k,h in enumerate(H):
        for i in range(h): coin(-3+k*1.0+random.uniform(-.025,.025),random.uniform(-.025,.025),i*.1,g if (i+k)%5 else s,.41,.095)
    G=M("#23a05a",.3,coat=1); P=[(-3+k,h*.1+.55) for k,h in enumerate(H)]
    for a,b in zip(P,P[1:]): rod((a[0],0,a[1]),(b[0],0,b[1]),.055,G)
    for p in P: sph(p[0],0,p[1],.095,G)
    a=P[-1]; mesh([(0,-.05,.45),(-.2,-.05,.0),(.2,-.05,0),(0,.05,.45),(-.2,.05,0),(.2,.05,0)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],G,loc=(a[0]+.05,0,a[1]+.05),rot=(0,38,0))
    cam((-1.0,-10.6,2.6),(.1,0,1.3),46,5); return .5
@scene
def groundwater():
    sky(38,150,.12,.4)
    L=[("#5f7f35","#7f9a45",.25),("#7d5a38","#64452a",1.1),("#b08a58","#94703f",1.0),("#8c8272","#6d6557",.7)]; z=0
    for a,b,h in L: z-=h; box(0,3,z,13,6,h,M(a,.95,c2=b,ns=2.2,bump=.7,bs=9),.03)
    z-=1.1; box(0,3,z,13,6,1.1,M("#2f8fc0",.05,trans=.75,ior=1.33,c2="#1d6ea6",ns=1.2),0); box(0,3.2,z,12.9,5.6,1.0,M("#185a88",.6),0)
    for i in range(60): rock(random.uniform(-6.4,6.4),random.uniform(-.06,.1),z+random.uniform(.05,1.05),random.uniform(.06,.15),M("#a89f8c",.8),i)
    z-=.9; box(0,3,z,13,6,.9,M("#4a433c",.95,c2="#38322d",ns=3,bump=.8,bs=6),.03)
    blades(area(-6.4,6.4,.1,5.9),26000,.22,.012,LEAF("#4f7a2a","#8aa543"))
    p=M("#2a6fb0",.4); st=STEEL(.4)
    rod((0,-.05,-4.6),(0,-.05,.2),.09,M("#d5dadd",.4)); cyl(0,.0,0,.16,1.5,p,.02); cyl(0,0,1.5,.2,.12,p,.02); rod((0,-.05,1.2),(0,-.65,1.12),.075,p); rod((0,-.65,1.12),(0,-.72,.95),.075,p); rod((0,.1,1.68),(1.35,.25,1.2),.045,p); rod((0,0,1.5),(0,0,1.85),.05,st)
    for x,y,h in((-4.4,3.6,3.4),(4.6,4.2,3.0)): tree(x,y,0,h)
    cam((2.6,-13.6,1.6),(0,1,-1.1),40); return .1

@scene
def panel_dharm():
    plain("#1c0f14",.4); flat(M("#4a1f1a",.3,c2="#38150f",ns=1),60); lamp(-4,-3,6,700,3,"#ffcf9a"); lamp(4,4,5,300,3,"#ffb870"); F=[MAR("#f08a12"),MAR("#f6c21f"),M("#c9203a",.7)]
    for i in range(7): x=-3.6+i*1.2; diya(x,1.7+.12*(i-3)**2*.4,0,.8)
    diya(0,-.2,0,1.5)
    for i in range(40): a=i/40*6.283; sph(1.05*math.cos(a),-.2+1.05*math.sin(a),.11,.13,F[i//2%2],seg=14)
    for i in range(120): sph(random.uniform(-4,4),random.uniform(-2.2,3.4),.02,.09,F[2],(1.3,.8,.25),10,rot=(0,0,random.uniform(0,180)))
    cam((.3,-5.6,2.1),(0,.3,.35),44,2.8,(0,-.4,.5)); return .8
@scene
def panel_bazar():
    plain("#182338",.7); flat(M("#1a2740",.12),60); lamp(-4,-4,6,900,3,"#fff0d8"); lamp(5,1,5,450,3,"#cfe0ff"); g=GOLD(.2)
    def bar(x,y,z,r): 
        V=[(-1,-.45,0),(1,-.45,0),(1,.45,0),(-1,.45,0),(-.85,-.32,.36),(.85,-.32,.36),(.85,.32,.36),(-.85,.32,.36)]; o=mesh(V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],g,loc=(x,y,z),rot=(0,0,r)); b=o.modifiers.new("b","BEVEL"); b.width=.035; b.segments=3
    for z,n in enumerate((4,3,2,1)):
        for i in range(n): bar(-1.2+0,-.0+(i-(n-1)/2)*.95,z*.365,0+z%1)
    s=STEEL(.22)
    for k,h in enumerate((4,7,10,13)):
        for i in range(h): coin(.9+k*.95,.35+random.uniform(-.02,.02),i*.09,s if k%2 else g,.4,.085)
    cam((.7,-8.4,2.9),(.75,.1,.8),44,4); return .3

if __name__=="__main__": main()

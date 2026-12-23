"""Draws every large figure in Thirst and writes them to forms.blood as run-length text.

Run it from the project folder: uv run --with pillow --with numpy --with scipy python tools/forms.py
"""
import numpy as np, math, os, sys
from PIL import Image, ImageDraw
from scipy import ndimage as nd
W,HH=132,92
def rgb(h): return np.array([(h>>16)&255,(h>>8)&255,h&255],float)
def curve(P,n=8,closed=True):
    """A smooth line through points; a point with a third value 1 stays a sharp corner."""
    out=[]; N=len(P)
    for i in range(N if closed else N-1):
        p0,p1,p2,p3=[P[(i+k)%N] if closed else P[min(max(i+k,0),N-1)] for k in(-1,0,1,2)]
        if len(p1)>2: p0=p1
        if len(p2)>2: p3=p2
        for t in np.linspace(0,1,n,endpoint=False):
            f=lambda a,b,c,d:.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)
            out.append((f(p0[0],p1[0],p2[0],p3[0]),f(p0[1],p1[1],p2[1],p3[1])))
    if not closed: out.append(tuple(P[-1][:2]))
    return out
class Pic:
    def __init__(s,w,h,S=1,ox=0,oy=0): s.w,s.h,s.S,s.ox,s.oy=w,h,S,ox,oy; s.c=np.zeros((h,w,3)); s.a=np.zeros((h,w),bool); s.g=np.zeros((h,w,3)); s.sec=''; s.show=None
    def vis(s): return s.show is None or s.sec in s.show
    def T(s,P): return [(p[0]*s.S+s.ox,p[1]*s.S+s.oy) for p in P]
    def mask(s,P,smooth=True):
        q=s.T(curve(P) if smooth else P); K=4
        im=Image.new('L',(s.w*K,s.h*K)); ImageDraw.Draw(im).polygon([((x+.5)*K,(y+.5)*K) for x,y in q],fill=255)
        return np.asarray(im.resize((s.w,s.h),Image.BOX))>120
    def fill(s,m,ramp,light=(-1,-1),rim=None,grad=(0,0,0),line=True,far=2):
        """Ramp runs dark to light. Shade by depth from the lit edge, then a thin rim and a dark outline."""
        if not m.any() or not s.vis(): return
        R=[rgb(c) for c in ramp]; n=len(R)
        ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        yy,xx=np.mgrid[0:s.h,0:s.w]
        lx,ly=light; u=((xx-(x0+x1)/2)*lx/max(x1-x0,1)+(yy-(y0+y1)/2)*ly/max(y1-y0,1))
        v=.5+u*.75+grad[0]+grad[2]*np.sin(xx*grad[1])
        bay=np.array([[0,2],[3,1]])[yy%2,xx%2]/4-.375
        idx=np.clip(((v+bay*.11)*n).astype(int),0,n-1)
        col=np.array(R)[idx]
        if line:
            e=m&~nd.binary_erosion(m); col[e]=R[0]*.55
        if rim is not None:
            sh=lambda dx,dy:np.roll(np.roll(m,dy,0),dx,1)
            e=m&~(sh(-1 if lx>0 else 1,0)&sh(0,1 if ly<0 else -1)); col[e]=rgb(rim)
        s.c[m]=col[m]; s.a|=m
    def part(s,P,ramp,smooth=True,**k): s.fill(s.mask(P,smooth),ramp,**k)
    def line(s,P,c,w=1,smooth=True):
        q=s.T(curve(P,closed=False) if smooth else P); im=Image.new('L',(s.w,s.h)); ImageDraw.Draw(im).line([(round(x),round(y)) for x,y in q],fill=255,width=max(1,round(w*s.S)))
        m=np.asarray(im)>0
        if not s.vis(): return
        s.c[m]=rgb(c); s.a|=m
    def dot(s,x,y,c,w=1,h=1,glow=None,r=0):
        if not s.vis(): return
        X,Y=round(x*s.S+s.ox),round(y*s.S+s.oy); ww,hh=max(1,round(w*s.S)),max(1,round(h*s.S))
        s.c[max(Y,0):Y+hh,max(X,0):X+ww]=rgb(c); s.a[max(Y,0):Y+hh,max(X,0):X+ww]=True
        if glow: s.glow(x+w/2,y+h/2,r,glow)
    def glow(s,x,y,r,c,k=1):
        if not s.vis(): return
        yy,xx=np.mgrid[0:s.h,0:s.w]; d=np.hypot(xx-(x*s.S+s.ox),yy-(y*s.S+s.oy))/max(r*s.S,1)
        q=np.floor(np.clip(1-d,0,1)*5)/5; s.g+=rgb(c)*(q*q*k)[...,None]
def mir(P): return [(-p[0],)+tuple(p[1:]) for p in P]
def both(P): return P,mir(P)
# ---------------------------------------------------------------- figures: x is 0 at the middle, y is 0 at the feet
def blade(ax,ay,ang,L,w,bend=0):
    a=math.radians(ang); dx,dy=math.cos(a),-math.sin(a); nx,ny=-dy,dx
    P=lambda t,o:(ax+dx*L*t+nx*(o*w+bend*t*t*L),ay+dy*L*t+ny*(o*w+bend*t*t*L))
    return [P(0,-.35),P(.35,-.75),P(.7,-.45),P(1,0)+(1,),P(.72,.35),P(.35,.6),P(0,.35)]
def sovereign(p,t):
    p.sec='wings'
    f=math.sin(t); red=[0x2A0410,0x5A0818,0x98102A,0xD81C3C,0xFF5468]
    for sg in(1,-1):
        B=[(72,40,5),(56,50,6),(38,54,6.5),(20,50,6),(2,42,5.5),(-16,32,4.5)]
        for i,(ang,L,w) in enumerate(B):
            q=blade(5,-46+i*1.6,ang+f*(4-i*.5)+2*math.sin(t+i),L,w,-.10)
            q=[(sg*x[0],)+tuple(x[1:]) for x in q]; p.part(q,red,light=(-sg*.4,-1),rim=0xFF98A0 if i%2==0 else 0xFF5468)
            m=[q[0][0]*.5+q[6][0]*.5,q[0][1]*.5+q[6][1]*.5]; p.line([m,((m[0]+q[3][0])/2,(m[1]+q[3][1])/2)],0xFF98A0,.6,False)
    p.sec='cape'
    # cape behind
    p.part([(-7,-47,1),(-13,-30),(-19-2*f,-12),(-25-3*f,2,1),(-17,-3),(-11,3,1),(-3,-3),(4,3,1),(11,-3),(16,2,1),(20,-4),(27-3*f,1,1),(18-2*f,-14),(13,-30),(7,-47,1)],[0x14060E,0x2A0814,0x480C1E,0x6C1028],light=(-.7,-.6),grad=(0,.55,.16),rim=None)
    p.sec='legs'
    # legs
    for sg,ox in((-1,-1),(1,1)):
        p.part([(sg*1+0,-26,1),(sg*6,-26),(sg*6.5,-14),(sg*5.5,-3),(sg*8,0,1),(sg*2,0,1),(sg*2.2,-12)],[0x100C18,0x1E1828,0x342C44,0x5C5470],light=(-.8,-.2),rim=0x8C84A8 if sg<0 else None)
        p.line([(sg*2.5,-13),(sg*6,-14.5)],0xD8A848,1,False)
    p.sec='tails'
    # coat tails
    for q in both([(1,-29,1),(8,-28),(11,-14),(13+f,-3,1),(8,-7),(5,-14)]): p.part(q,[0x180810,0x34101E,0x5C162C,0x8A2038],light=(-.8,-.4),rim=0xC83850)
    p.sec='torso'
    # torso
    p.part([(-9,-46),(-7.5,-37),(-5,-30),(-6.5,-25,1),(6.5,-25,1),(5,-30),(7.5,-37),(9,-46),(0,-49)],[0x14101C,0x241C30,0x3E3450,0x645878],light=(-.9,-.4),rim=0xA8A0C4)
    p.part([(-3,-47,1),(3,-47,1),(1.5,-39),(0,-34,1),(-1.5,-39)],[0x7C0C20,0xC01C34,0xF04858],light=(-1,-.5))
    for y in(-41,-36): p.line([(-7,y),(-2,y+2)],0xD8A848,.8,False); p.line([(7,y),(2,y+2)],0xA87830,.8,False)
    p.line([(-6,-29),(0,-27.5),(6,-29)],0xF0C860,1.3,False); p.dot(-1,-29,0xFF4058,2.4,2.4,0xFF2040,6)
    p.sec='larm'
    # left arm open with blood magic, right arm on sword
    p.part([(-8,-46),(-13,-43),(-18,-34),(-23,-31),(-22,-28),(-16,-29),(-10,-37)],[0x14101C,0x2A2238,0x4A4060,0x786C90],light=(-.5,-1),rim=0xA8A0C4)
    for i in range(4): p.line([(-23,-30),(-25-(i%2),-33+i*1.7),(-28+(i==3)*2,-35+i*2.6)],0xF0E0E4,.9)
    p.sec='magic'
    p.glow(-29,-35,10,0xFF1838,.9)
    for i in range(5):
        a=t+i*1.257; p.dot(-29+math.cos(a)*4.5,-36+math.sin(a)*2.6,0xFF6078 if i%2 else 0xD81838,1.6,1.6)
    p.dot(-30.5,-37.5,0xFFD0D4,2.6,2.6)
    p.sec='sword'
    # sword
    p.part([(17.5,-30,1),(23.5,-32.5,1),(33,-4),(36,5,1),(28.5,0)],[0x7C0C20,0xD81C3C,0xFF6878,0xFFD8DC],smooth=False,light=(1,-.3),rim=0xFFE8E8)
    p.line([(14.5,-28.5),(26,-33)],0xF0C860,1.8,False); p.line([(20.3,-31),(17.5,-39)],0x3A2030,1.8,False); p.dot(16.3,-41.5,0xFF4058,2.4,2.4,0xFF2040,6)
    p.sec='rarm'
    p.part([(8,-46),(13,-43),(17,-37),(20,-35),(18.5,-31.5),(13,-33),(9,-38)],[0x0E0A14,0x1C1626,0x342C46,0x5C5274],light=(-.4,-1),rim=0x786C90); p.dot(17,-36,0xF0E0E4,3,3)
    p.sec='pauld'
    # pauldrons
    for sg in(1,-1):
        for k,(a,b,c) in enumerate(((17,-54,-44),(14,-50,-41))):
            p.part([(sg*4,-49+k*3),(sg*10,-51+k*3),(sg*a,b,1),(sg*13,-45+k*3),(sg*9,c)],[0x201828,0x40344E,0x746488,0xB8A8C8],light=(-.8,-.8),rim=0xF0C860)
    p.sec='collar'
    # collar
    for q in both([(2,-46,1),(9,-49),(12,-62,1),(7,-56),(4,-50)]): p.part(q,[0x480818,0x8A1028,0xD02040],light=(-1,-.5),rim=0xF0C860)
    head(p,t,hair=[0x6A6488,0xA8A0C0,0xDCD6E8,0xFFFFFF],skin=[0x8878A0,0xD0BCD0,0xF4E8F0,0xFFFFFF],eye=0xFF1838)
    p.sec='crown'
    # crown of floating shards
    for i,(x,h) in enumerate(((-7,5),(-3.6,7),(0,10),(3.6,7),(7,5))):
        y=-69.5+abs(x)*.35+math.sin(t+i)*.7; p.part([(x-1.4,y,1),(x,y-h,1),(x+1.4,y,1),(x,y+2,1)],[0x98102A,0xE82844,0xFF9098],smooth=False,light=(-1,-.4),rim=0xFFC8CC)
    p.glow(0,-78,11,0xFF1838,.35)
def head(p,t,hair,skin,eye):
    w=math.sin(t)
    p.sec='hairb'
    # hair behind, blown to the right
    p.part([(-6,-64),(-8,-56),(-9,-47),(-6,-41,1),(-5,-50),(5,-50),(9,-44),(15+w,-40),(24+2*w,-42+w,1),(17,-47),(22+2*w,-51-w,1),(13,-53),(9,-60),(5,-67),(0,-69)],hair,light=(-.7,-.7),rim=None,grad=(0,.9,.12))
    p.sec='face'
    p.part([(-5,-62),(-5,-55),(-3,-50.5),(0,-48,1),(3,-50.5),(5,-55),(5,-62),(0,-65)],skin,light=(-1,-.35))
    p.line([(-4.4,-59.5),(-1.4,-57.8)],0x3A2438,1,False); p.line([(4.2,-59.5),(1.2,-57.8)],0x3A2438,1,False)
    for x in(-4.2,1.6): p.dot(x,-57.5,eye,2.6,1.8,eye,3.6); p.dot(x+.8,-57.5,0xFFF0E0,1,1)
    p.line([(0,-56),(.4,-53.8)],0xA88898,.6,False); p.line([(-1.7,-51.8),(1.8,-52)],0x6A1C30,.8,False); p.dot(-1.6,-51.2,0xFFFFFF,.9,1.3); p.dot(1.1,-51.2,0xFFFFFF,.9,1.3)
    p.sec='fringe'
    # fringe
    p.part([(-6.5,-57),(-7,-64),(-2,-69.5),(4,-69),(7.5,-63),(7,-55,1),(5,-61),(2,-64),(-.5,-57.5,1),(-2,-63),(-4.5,-60),(-6.2,-52,1)],hair,light=(-.7,-.8),rim=hair[-1])
def umbra(p,t):
    f=math.sin(t); vio=[0x08060F,0x120E22,0x1E1838,0x302858]; edge=0x9068F0
    p.sec='scythe'
    # scythe behind
    p.line([(-35,3),(24.5,-73)],0x4A3C68,3.2,False); p.line([(-35.8,2.4),(23.6,-73.4)],0xB0A0E0,1,False)
    p.part([(21,-68,1),(27,-74),(20,-84),(3,-89),(-18,-85),(-36,-71,1),(-17,-78),(2,-79),(14,-74)],[0x20304C,0x3C6890,0x78C8E8,0xE0FFFF],light=(-.3,-1),rim=0xE8FFFF)
    p.line([(-31,-74),(-15,-80),(3,-81),(16,-76)],0x50E0FF,.8); p.glow(-6,-82,26,0x20A8E8,.35)
    p.sec='stream'
    # cloak: ragged streamers
    for sg in(1,-1):
        for i in range(6):
            x=9+i*6.2; L=6-i*7.5; s=math.sin(t+i*.9+sg)*2.5
            p.part([(sg*3,-48),(sg*(x*.55+4),-40+i*1.6),(sg*(x+3),-24-i*1.2+s*.4),(sg*(x+8+s),L-6-i*.8,1),(sg*(x-1),-18-i*2),(sg*(x*.4),-26)],vio,light=(-.6,-.8),rim=edge if i%2 else 0x5C44A8)
    p.sec='cloak'
    p.part([(-10,-50),(-15,-32),(-17-f,-14),(-13,2,1),(-9,-8),(-6-f,4,1),(-2,-7),(2+f,5,1),(5,-7),(10,3,1),(13,-9),(17+f,-14),(15,-32),(10,-50)],vio,light=(-.8,-.5),grad=(0,.7,.13),rim=0x4A3890)
    for x in(-9,-4,4,9): p.line([(x*.5,-42),(x*.8,-26),(x*1.15,-6)],0x0A0814,1)
    p.sec='sigil'
    # glowing chest sigil
    p.line([(-5,-41),(0,-33),(5,-41)],0x50E0FF,1,False); p.line([(0,-43),(0,-28)],0x50E0FF,1,False); p.glow(0,-36,12,0x20B0F0,.6)
    p.sec='uarms'
    # arms with long claws
    for sg in(1,-1):
        d=f*sg
        p.part([(sg*8,-50),(sg*17,-47),(sg*25,-37),(sg*29,-28+d),(sg*24,-27+d),(sg*17,-35),(sg*9,-39)],vio,light=(-.6,-1),rim=edge)
        for i in range(4): p.line([(sg*27,-29+d),(sg*(31+2*i-1),-24+d+i*1.2-(3 if i==3 else 0)),(sg*(32+i*2.2-(i==0)*3),-15+d-i*2.7)],0xB8F4FF if i%2 else 0x78D0F0,1)
        p.glow(sg*31,-23,9,0x3090F0,.5)
    p.sec='spikes'
    # shoulders: spikes
    for sg in(1,-1):
        for k in range(3): p.part([(sg*(5+k*3),-49+k),(sg*(11+k*5),-63+k*5,1),(sg*(11+k*3),-46+k*2)],[0x141026,0x2C2450,0x5444A0],smooth=False,light=(-.7,-.8),rim=edge)
    p.sec='hood'
    # hood
    p.part([(-11,-47),(-11,-58),(-7,-67),(1,-76,1),(6,-68),(11,-58),(11,-47),(0,-43,1)],[0x0C0918,0x1C1636,0x342A62,0x5848A0],light=(-.8,-.7),rim=0xA888FF)
    p.sec='void'
    p.part([(-7,-49),(-7.5,-57),(-4,-63.5),(0,-66,1),(4,-63.5),(7.5,-57),(7,-49),(0,-45,1)],[0x020206,0x05040C],line=False)
    # burning eyes with trails
    for sg in(1,-1):
        p.part([(sg*1.4,-55,1),(sg*6.4,-59,1),(sg*5,-54.6),(sg*2.4,-53.4)],[0x40D8FF,0xC8FFFF],smooth=False,line=False)
        p.line([(sg*6,-58.5),(sg*10,-62-f),(sg*13,-68-2*f)],0x50E0FF,.9); p.glow(sg*4,-56,9,0x20B8FF,1)
    for i,x in enumerate((-3,-1,1,3)): p.line([(x,-50),(x*.8,-48+(i%2))],0x3C6890,.7,False)
def direwolf(p,t):
    f=math.sin(t); fur=[0x120E16,0x241E2A,0x443A48,0x786A78]; mem=[0x1C060A,0x3C0C12,0x641418,0x902420]; hot=0xFF5A20
    p.sec='dwings'
    # wings
    for sg in(1,-1):
        k=f*2.5
        J=(sg*30,-76-k); tips=[(sg*58,-58-k),(sg*62,-30-k*.6),(sg*47,-12),(sg*28,-8)]
        P=[(sg*8,-50,1),J+(1,),tips[0]+(1,),(sg*53,-42),tips[1]+(1,),(sg*48,-27),tips[2]+(1,),(sg*37,-22),tips[3]+(1,),(sg*14,-28,1)]
        p.part(P,mem,light=(-.5*sg,-1),grad=(0,.35,.1),rim=None)
        for q in tips: p.line([J,((J[0]+q[0])/2+sg*2,(J[1]+q[1])/2-2),q],0x140608,1.4); 
        p.line([(sg*8,-50),(sg*18,-66),J],0x3A2C34,4); p.line([(sg*8,-51.5),(sg*18,-68),(J[0],J[1]-1)],0xA08890,1)
        for q in tips: p.line([(J[0]*.35+q[0]*.65,J[1]*.35+q[1]*.65),q],0xE07040,.8,False)
        p.part([(J[0]-sg*1.5,J[1]+2,1),(J[0]+sg*2,J[1]-9,1),(J[0]+sg*3,J[1]+1,1)],[0xB0A090,0xF0E8D8],smooth=False)
    p.sec='dlegs'
    for sg in(1,-1):
        p.part([(sg*3,-26),(sg*11,-26),(sg*14,-17),(sg*10,-9),(sg*12,-3),(sg*16,0,1),(sg*5,0,1),(sg*6,-9),(sg*3,-17)],fur,light=(-.8,-.5),rim=0x988894)
        for i in range(3): p.part([(sg*(6+i*3.4),-2,1),(sg*(8.5+i*3.4),-2,1),(sg*(8+i*3.6),2,1)],[0xC8BCA8,0xF8F0E0],smooth=False)
    p.sec='dtorso'
    # torso, a huge V
    p.part([(-20,-50),(-17,-39),(-10,-29),(-9,-22),(9,-22),(10,-29),(17,-39),(20,-50),(9,-58),(-9,-58)],fur,light=(-.8,-.6),rim=0x988894)
    for sg in(1,-1):
        p.line([(sg*1,-43),(sg*8,-40),(sg*13,-45)],0x120E16,1.2); 
        for y in(-37,-32,-27): p.line([(sg*1.5,y),(sg*6.5,y-1)],0x120E16,1,False)
    p.sec='cracks'
    # molten cracks
    for q in([(0,-49),(-2,-44),(1,-39),(-1,-33),(0,-27)],[(-2,-44),(-8,-47),(-13,-44)],[(1,-39),(7,-43),(12,-49)],[(-1,-33),(-6,-34)],[(0,-30),(6,-32)]): p.line(q,hot,1.3,False); p.line(q[:3],0xFFD070,.7,False)
    p.glow(0,-41,17,0xFF3808,.55+.2*f)
    p.sec='darms'
    # arms to the ground, giant claws
    for sg in(1,-1):
        d=f*sg*.8; p.sec='darms'
        p.part([(sg*15,-55),(sg*25,-52),(sg*30,-40),(sg*31,-28),(sg*35,-17+d),(sg*27,-12+d),(sg*23,-23),(sg*20,-34),(sg*15,-43)],fur,light=(-.7,-.8),rim=0x988894)
        for i in range(4): p.line([(sg*(22+i*.8),-28+i*4),(sg*(20-i*.3),-24+i*4)],0x786A78,.9,False)
        p.part([(sg*25,-20+d),(sg*36,-21+d),(sg*40,-13+d),(sg*36,-8+d),(sg*26,-8+d),(sg*22,-13+d)],fur,light=(-.7,-.9),rim=0x988894)
        for i in range(4):
            x=23.5+i*4.4; L=(11,14,13.5,10)[i]; b=(-3.5,-1.5,1,3.5)[i]
            p.part([(sg*(x-.4),-10+d,1),(sg*(x+3.2),-10+d,1),(sg*(x+3+b*.7),-10+d+L*.55),(sg*(x+1.2+b),-10+d+L,1),(sg*(x+.2+b*.5),-10+d+L*.5)],[0x4A3830,0xA89080,0xF0E4D0],light=(-1,-.5),rim=0xFFFFFF)
        p.sec='acracks'; p.line([(sg*21,-51),(sg*26,-44),(sg*25,-37),(sg*29,-30)],hot,1,False); p.glow(sg*25,-41,8,0xFF3808,.4)
    p.sec='mane'
    # mane: spikes of fur
    for i in range(13):
        a=math.radians(-28+i*(236/12)); L=19+(i%2)*4+math.sin(t+i)*.8; c,s=math.cos(a),math.sin(a)
        p.part([(c*7-s*4.6,-58-s*7-c*4.6,1),(c*L,-58-s*L*.86,1),(c*7+s*4.6,-58-s*7+c*4.6,1)],[0x3A3440,0x7C7280,0xC4BCC4,0xF4F0F0],smooth=False,light=(-.7,-.7),rim=0xF4F0F0 if i%2 else None)
    p.sec='horns'
    # horns
    for sg in(1,-1):
        p.part([(sg*4,-66,1),(sg*9,-65),(sg*20,-70),(sg*25,-80),(sg*21,-91,1),(sg*20,-80),(sg*15,-74),(sg*7,-71)],[0x2A1C18,0x5C4438,0xA48C70,0xE8D8B8],light=(-.7,-.8),rim=0xF4E8CC)
        for i,(x,y) in enumerate(((11,-68),(15.5,-71),(19.5,-76))): p.line([(sg*x,y),(sg*(x-1),y-4)],0x3A2820,.8,False)
        p.part([(sg*7,-64,1),(sg*14,-71,1),(sg*11,-60,1)],[0x443A48,0x988894],smooth=False,rim=0xC4BCC4)
    p.sec='wolf'
    # wolf's head from the front
    p.part([(-9,-63),(-10,-57),(-6,-52),(-5,-45),(0,-42),(5,-45),(6,-52),(10,-57),(9,-63),(4,-69),(-4,-69)],[0x2C2630,0x5C5260,0x9C909C,0xD8D0D4],light=(-.8,-.8))
    p.part([(-3,-61,1),(3,-61,1),(4,-50),(3,-47.5),(-3,-47.5),(-4,-50)],[0x6C6070,0xACA0AC,0xE8E0E4],light=(-1,-.6),line=False)
    p.part([(-3,-52.5,1),(3,-52.5,1),(0,-49,1)],[0x08060A,0x1C161E],smooth=False)
    for sg in(1,-1):
        p.line([(sg*1,-60.5),(sg*7.5,-64)],0x16101A,1.8,False)
        p.part([(sg*2,-58.4,1),(sg*7.6,-62,1),(sg*6.4,-57.6,1)],[0xFF5010,0xFFE080],smooth=False,line=False); p.glow(sg*5,-59,9,0xFF3000,1); p.line([(sg*7,-61.5),(sg*12,-65-f)],0xFF6020,.8,False)
    p.part([(-5,-47.5,1),(5,-47.5,1),(3.5,-41),(0,-39.5),(-3.5,-41)],[0x300408,0x6A0C10])
    for x,h in((-4.2,4.5),(-1.8,2),(.6,2),(2.8,4.5)): p.part([(x,-47.5,1),(x+1.9,-47.5,1),(x+1,-47.5+h,1)],[0xF0E8E0,0xFFFFFF],smooth=False,line=False)
    for x in(-2.6,1.2): p.part([(x,-40.5,1),(x+1.6,-40.5,1),(x+.8,-43.5,1)],[0xF0E8E0,0xFFFFFF],smooth=False,line=False)

def lum(c): return (c[...,0]*3+c[...,1]*6+c[...,2])/10
def remap(p,ramp,test):
    """Repaints the pixels `test` picks with a ramp, by how bright they were."""
    R=np.array([rgb(c) for c in ramp]); m=test(p.c)&p.a; k=np.clip(lum(p.c)/200*(len(R)-1),0,len(R)-1.001); i=k.astype(int); f=(k-i)[...,None]
    p.c[m]=(R[i]*(1-f)+R[i+1]*f)[m]
RED=lambda c:(c[...,0]>c[...,1]*1.55+8)&(c[...,0]>c[...,2]*1.25+6)
ANY=lambda c:np.ones(c.shape[:2],bool)
SOV_BODY=['legs','tails','torso','larm','rarm']
def draw(p,fn,t,*passes):
    for q in passes: p.show=set(q); fn(p,t)
    p.show=None
def noble(p,t,rank,back):
    if back:
        order=[SOV_BODY+(['sword'] if rank>1 else []),['cape']]+([['wings']] if rank==3 else [])+[['pauld'] if rank>1 else ['none'],['collar','hairb','fringe']]+([['crown']] if rank==3 else [])
        draw(p,sovereign,t,*order); p.part([(-6,-64),(-7,-54),(-6,-45,1),(-2,-42,1),(3,-43,1),(6,-46,1),(7,-55),(6,-64),(0,-69)],HAIR[rank],light=(-.7,-.7),grad=(0,.9,.12))
    else: draw(p,sovereign,t,{1:['cape','face','collar','hairb','fringe']+SOV_BODY,2:['cape','face','collar','hairb','fringe','sword','pauld','magic']+SOV_BODY,3:['wings','cape','face','collar','hairb','fringe','sword','pauld','magic','crown']+SOV_BODY}[rank])
    if rank<3: remap(p,HAIR[rank],lambda c:HMASK(p,t))
HAIR={1:[0x0C0810,0x1C1624,0x342A44,0x6A5C88],2:[0x0C0810,0x1C1624,0x342A44,0x6A5C88],3:[0x6A6488,0xA8A0C0,0xDCD6E8,0xFFFFFF]}
def HMASK(p,t):
    q=Pic(p.w,p.h,p.S,p.ox,p.oy); draw(q,sovereign,t,['hairb','fringe']); r=Pic(p.w,p.h,p.S,p.ox,p.oy); draw(r,sovereign,t,['face','collar','pauld']); c=np.abs(q.c-p.c).sum(2)<6
    return q.a&c
def shade(p,t,rank,back):
    base=['cloak','uarms','hood']; extra={1:[],2:['spikes'],3:['spikes','stream']}[rank]
    if back: draw(p,umbra,t,*([['stream']] if rank==3 else []),['uarms'],['cloak'],['spikes'] if rank>1 else ['none'],['hood'],['scythe'] if rank==3 else ['none'])
    else: draw(p,umbra,t,(['scythe'] if rank==3 else [])+base+extra+['void']+(['sigil'] if rank>1 else []))
def beast(p,t,rank,back):
    if back:
        draw(p,direwolf,t,['dlegs','dtorso','darms'],['dwings'] if rank==3 else ['none'],['mane'] if rank>1 else ['none'])
        p.part([(-9,-63),(-11,-54),(-7,-46),(0,-40,1),(7,-46),(11,-54),(9,-63),(4,-69),(-4,-69)],[0x3A3440,0x7C7280,0xC4BCC4,0xF4F0F0] if rank>1 else [0x241E2A,0x443A48,0x786A78],light=(-.7,-.8),grad=(0,.9,.15)); draw(p,direwolf,t,['horns'] if rank==3 else ['none'])
    else: draw(p,direwolf,t,['dlegs','dtorso','darms','wolf']+{1:[],2:['mane'],3:['mane','horns','cracks','acracks','dwings']}[rank])
    if rank<3: remap(p,{1:[0x140C08,0x3A2618,0x6E4A30,0xB08860,0xE8D0A8],2:[0x160E0C,0x40302A,0x806450,0xC8A884,0xF8ECD0]}[rank],lambda c:(np.ptp(c,axis=2)<34)&(lum(c)<222))
# ---- the people you fight
def rival(p,t):
    draw(p,sovereign,t,['cape','face','collar','hairb','fringe','pauld']+SOV_BODY); remap(p,[0x100818,0x2C1048,0x5A2090,0x9A50D8,0xE0B0FF],RED)
def sire(p,t):
    draw(p,sovereign,t,['wings','cape','face','collar','hairb','fringe','pauld','crown','magic']+SOV_BODY)
    remap(p,[0x0A0A08,0x26281C,0x5A5A30,0xA89838,0xF8E070],RED)
    for x in(-4.2,1.6): p.dot(x,-57.5,0xFF3020,2.6,1.8,0xFF2010,3.6)
def hunter(p,t):
    draw(p,sovereign,t,['legs','tails','torso','larm','rarm','face']); remap(p,[0x1A100A,0x3A2414,0x6A4426,0x9C7040,0xD0A468],lambda c:~((lum(c)>190)|((c[...,0]>200)&(c[...,1]>150))))
    p.part([(-4.6,-55),(4.6,-55),(4,-48),(0,-44,1),(-4,-48)],[0x4A1010,0x8C2020,0xC83C34],light=(-1,-.5))
    p.part([(-14,-60),(14,-60),(9,-63),(-9,-63)],[0x1C120C,0x3A2618,0x5A3C26],light=(-.5,-1),rim=0x8A6440); p.part([(-7,-62,1),(7,-62,1),(5.5,-72),(-5.5,-72)],[0x1C120C,0x3A2618,0x5A3C26],light=(-.8,-.6),rim=0x8A6440); p.line([(-6.5,-63.5),(6.5,-63.5)],0xD8A030,1.4,False)
    for x in(-3.6,1.6): p.dot(x,-57.6,0xF0E8D8,2,1.2)
    p.line([(-36,-34),(-14,-34)],0x5A3820,2.6,False); p.part([(-34,-48,1),(-31,-42),(-30,-34),(-31,-26),(-34,-20,1),(-28,-27),(-27,-34),(-28,-41)],[0x40404C,0x8C8C9C,0xD8D8E8],rim=0xFFFFFF); p.line([(-34,-48),(-20,-34),(-34,-20)],0xC8C0B0,.6,False); p.line([(-40,-35.5),(-22,-35.5)],0xE8E8F8,1,False)
def priest(p,t):
    f=math.sin(t); wh=[0x5A5470,0xA8A0B8,0xE4DCE8,0xFFFFFF]
    p.part([(-9,-47),(-13,-26),(-19-f,1,1),(-8,3),(0,1),(8,3),(19+f,1,1),(13,-26),(9,-47)],wh,light=(-.8,-.4),grad=(0,.6,.12),rim=0xFFF4D0)
    p.part([(-3.4,-47,1),(3.4,-47,1),(4.6,2,1),(-4.6,2,1)],[0x6A1020,0xA82034,0xE04858],light=(-.8,-.5),rim=0xF0C860)
    for y in(-36,-14): p.line([(0,y-5),(0,y+5)],0xF8D860,1.3,False); p.line([(-2.6,y-1.6),(2.6,y-1.6)],0xF8D860,1.3,False)
    for sg in(1,-1): p.part([(sg*8,-47),(sg*16,-42),(sg*24,-31),(sg*22,-25),(sg*15,-30),(sg*9,-38)],wh,light=(-.6,-1),rim=0xF0C860); p.dot(sg*23-1.5,-31,0xE8C0A0,3.2,3.2)
    p.line([(23,4),(23,-70)],0x8A5A28,2,False); p.line([(23,-88),(23,-68)],0xF8E070,2.6,False); p.line([(16,-81),(30,-81)],0xF8E070,2.6,False); p.glow(23,-80,17,0xFFE060,1)
    draw(p,lambda q,u:head(q,u,[0x5A5868,0x9890A0,0xD8D4DC],[0x8A5A44,0xC89878,0xF0CCA8],0x4070C0),t,['face']); p.part([(-4.6,-54),(4.6,-54),(4,-47),(0,-40,1),(-4,-47)],[0x807C90,0xC0BCC8,0xF4F2F4],light=(-1,-.5))
    p.part([(-7,-60,1),(7,-60,1),(8.5,-72),(0,-84,1),(-8.5,-72)],wh,light=(-.8,-.6),rim=0xF0C860); p.line([(0,-81),(0,-61)],0xE8B840,1.6,False); p.line([(-6.4,-62),(6.4,-62)],0xE8B840,2,False)
def ghoul(p,t):
    draw(p,direwolf,t,['dlegs','dtorso','darms']); remap(p,[0x10140C,0x2E3A24,0x5C7044,0x94A870,0xD0E0A8],lambda c:lum(c)<205)
    p.part([(-13,-27,1),(13,-27,1),(15,-13,1),(8,-18),(4,-10,1),(-1,-18),(-6,-11,1),(-9,-18),(-15,-14,1)],[0x241A14,0x4A382A,0x6E5844],light=(-.7,-.7))
    p.part([(-9,-62),(-10,-54),(-6,-46),(0,-42),(6,-46),(10,-54),(9,-62),(4,-68),(-4,-68)],[0x2E3A24,0x5C7044,0x94A870,0xC8D8A0],light=(-.8,-.8),rim=0xD8E8B0)
    for sg in(1,-1): p.part([(sg*2,-58,1),(sg*8,-60),(sg*7.5,-54),(sg*3,-54)],[0x10140C,0x1C2414],line=False); p.dot(sg*5-1.4,-58,0xFFE840,2.8,2.6,0xF0D020,6)
    p.part([(-5.5,-50.5,1),(5.5,-50.5,1),(4,-43.5),(-4,-43.5)],[0x200808,0x501010]); 
    for x in(-4.6,-1.4,2.4): p.part([(x,-50.5,1),(x+2,-50.5,1),(x+1,-46.5,1)],[0xE8E0B8,0xFFFFFF],smooth=False,line=False)
# ---- your human shape: small, with every direction and step
HUMAN={'noble':dict(h=[0x120C1A,0x2C2238,0x54466C],s=[0xB48C9C,0xF0DCE0,0xFFF4F4],c=[0x240A18,0x5A1030,0x8E1C44],l=[0x140C16,0x2C2030],trim=0xF0C860,neck=0xF8F0F0,eye=0x701830),
 'shade':dict(h=[0x5C5C7C,0x9C9CBC,0xDCDCF0],s=[0xA898B4,0xE4D8E8,0xFFF8FF],c=[0x14142C,0x2A2C58,0x44488C],l=[0x101020,0x24243C],trim=0x8C80E0,neck=0x5C50B0,eye=0x304080),
 'beast':dict(h=[0x3A1C0C,0x74401C,0xB0703A],s=[0xA06C50,0xE4B494,0xFFDCBC],c=[0x20140C,0x4A3020,0x745034],l=[0x1C1814,0x3C342C],trim=0xD8C8A8,neck=0xB89C78,eye=0x603010),
 'unsworn':dict(h=[0x120C1A,0x241C34,0x44385C],s=[0xA898A4,0xE6DCE4,0xFFFFFF],c=[0x1C1430,0x3A2C54,0x584684],l=[0x100C1C,0x241C30],trim=0xC01C38,neck=0xC01C38,eye=0x5A2038)}
HUMAN.update({
 'v0':dict(h=[0x4A2410,0x8A4A24,0xB87040],s=[0xB07850,0xE8B890,0xFFDCB8],c=[0x24406A,0x4A7AB0,0x78A8D8],l=[0x3A2C24,0x5C4838],trim=0xE8E0D0,neck=0xE8E0D0,coat=7),
 'v1':dict(h=[0x9A6C20,0xD8A840,0xF8D880],s=[0xB88060,0xF0C4A0,0xFFE4CC],c=[0x6A2438,0xB05060,0xDC8088],l=[0x3A2C24,0x5C4838],trim=0xF0E0C0,neck=0xF0E0C0,coat=11,long=6),
 'v2':dict(h=[0x181210,0x3A2A20,0x5C4434],s=[0x6A4028,0xA06C48,0xC89068],c=[0x24502C,0x4A8A5A,0x78B880],l=[0x2C2824,0x4C443C],trim=0xE0D8A0,neck=0xE0D8A0,coat=7),
 'v3':dict(h=[0x707078,0xA8A8B0,0xDCDCE4],s=[0xA06C50,0xD8A080,0xF0C8AC],c=[0x4A3460,0x8A6AA0,0xB898D0],l=[0x3A2C24,0x5C4838],trim=0xE8E0D0,neck=0xE8E0D0,coat=11,long=4),
 'peddler':dict(h=[0x143838,0x2F6A6A,0x509898],s=[0x100C14,0x181020,0x201828],c=[0x143838,0x2F6A6A,0x509898],l=[0x201820,0x342830],trim=0xD8A840,neck=0xD8A840,coat=11,long=3)})
EYE=0xFE01FE
def human(cls,way,step):
    k=HUMAN[cls]; p=Pic(26,30,1,13,27); q={}
    def span(y,l,r,ramp):
        for x in range(l,r): 
            u=(x-l+.5)/(r-l); q[(x,y)]=ramp[2 if u<.3 else 1 if u<.72 else 0] if len(ramp)>2 else ramp[1 if u<.6 else 0]
    side=way=='side'; bob=1 if step in(1,3) else 0; folk='coat' in k; Y=(-21 if folk else -24)+bob; arm=6 if folk else 8; hand=Y+(16 if folk else 18)
    # legs
    a,b={0:(0,0),1:(0,2),2:(0,0),3:(2,0)}[step]
    if side:
        s0={0:(0,0),1:(-3,2),2:(0,0),3:(2,-3)}[step]
        for o in s0:
            for y in range(-6,0): span(y,-1+round(o*(y+6)/6),2+round(o*(y+6)/6),k['l'])
            span(-1,-1+o,3+o,[0x0C080C,0x241C20])
    else:
        for x,cut in((-3,a),(1,b)):
            for y in range(-6,-cut): span(y,x,x+2,k['l'])
            span(-1-cut,x-(1 if x<0 else 0),x+2+(0 if x<0 else 1),[0x0C080C,0x241C20])
    # long coat, flared and split
    for i in range(k.get('coat',12)):
        y=Y+9+i; w=([3,4,4,4,4,4,4] if k.get('coat')==7 else [3,4,4,4,3,3,4,4,5,5,5,6])[i]; sw=(1 if step==1 else -1 if step==3 else 0) if i>7 else 0
        if side: span(y,-w+1-(1 if i>8 else 0)-abs(sw),max(2,w-2)+(0 if i<8 else -1),k['c'])
        else: span(y,-w+min(sw,0),w+max(sw,0),k['c'])
        if way=='down' and i>6 and not folk:
            for x in(-1,0): q.pop((x,y),None) if i>8 else q.update({(x,y):k['c'][0]})
            if i>8:
                for x in(-1,0): q[(x,y)]=k['l'][0]
    for i in range(arm):
        y=Y+10+i
        if side: q[(0 if step in(0,2) else (1 if step==1 else -1)*(i//4),y)]=k['c'][0]; q[(1,y)]=k['c'][0]
        else: q[(-5,y)]=k['c'][1]; q[(4,y)]=k['c'][0]
    if side: q[(1,hand)]=k['s'][1]
    else: q[(-5,hand)]=k['s'][1]; q[(4,hand)]=k['s'][1]
    if way=='down':
        for i,w in enumerate((2,2,1,1)): 
            for x in range(-w,w): q[(x,Y+9+i)]=k['neck']
        if not folk:
            for i in range(9): q[(-2 if i<4 else -1,Y+9+i)]=k['trim'] if i>1 else k['neck']
        for x in range(-3,3): q[(x,Y+14)]=k['trim'] if x in(-1,0) else k['c'][0]
    # collar
    C={'noble':[k['c'][2],k['trim']],'shade':[k['c'][2],k['trim']],'beast':[0xB09878,0xE4D4B4],'unsworn':[k['c'][2],k['trim']]}.get(cls)
    if cls=='beast':
        for x in range(-6,6): 
            if not(side and x>3): q[(x,Y+9)]=C[(x+Y)%2]; q[(x,Y+8 if x%2 else Y+10)]=C[1]
    elif not folk:
        for i in range(4): 
            q[(-4-(i<2),Y+6+i)]=C[0]; 
            if not side: q[(3+(i<2),Y+6+i)]=C[0]
        q[(-5,Y+5)]=C[1]; 
        if not side: q[(4,Y+5)]=C[1]
    if way=='up':
        for x in range(-4,4): q[(x,Y+9)]=C[0] if C else k['trim']
    # head
    for i in range(9):
        w=[3,4,4,4,4,4,4,3,2][i]; span(Y+i,-w,w,k['s'] if not(way=='up') else k['h'])
    top=[3,4,4,4]
    for i in range(3): span(Y-1+i,-top[i],top[i],k['h'])
    if way=='down':
        for y in range(2,7 if cls!='shade' else 8): q[(-4,Y+y)]=k['h'][1]; q[(3,Y+y)]=k['h'][0]
        for x,y in{'noble':((-1,2),(0,2),(0,3),(-3,2),(2,2)),'shade':((-3,2),(-2,2),(-2,3),(-1,2),(-3,3),(1,2)),'beast':((-3,2),(-1,2),(1,2),(-2,3),(2,3),(0,2)),'unsworn':((-3,2),(0,2),(2,2))}.get(cls,((-3,2),(-2,2),(1,2),(2,2))): q[(x,Y+y)]=k['h'][1]
        for x in(-3,1): q[(x+(1 if x<0 else 0)-1+(0 if x<0 else 1),Y+4)]=k['h'][0]
        for x in(-2,1): q[(x,Y+5)]=EYE; q[(x,Y+4)]=k['h'][0]
        q[(-1,Y+7)]=k['s'][0]; q[(0,Y+7)]=k['s'][0]
    if side:
        for y in range(2,8): 
            for x in range(-4,0 if y<5 else -1): q[(x,Y+y)]=k['h'][1 if x>-4 else 2]
        for x in range(-1,3): q[(x,Y+2)]=k['h'][1]
        q[(2,Y+5)]=EYE; q[(2,Y+4)]=k['h'][0]; q[(4,Y+6)]=k['s'][2]; q[(3,Y+7)]=k['s'][0]
    if cls=='beast':
        for x,d in((-4,1),(-2,2),(0,1),(1,2),(3,1)):
            for j in range(d): q[(x,Y-2-j)]=k['h'][1]
        q[(-5,Y+2)]=k['h'][1]; 
        if not side: q[(4,Y+3)]=k['h'][0]
    if folk and k.get('long'):
        for i in range(k['long']):
            if way=='up':
                for x in range(-4,4): q[(x,Y+7+i)]=k['h'][1 if x<1 else 0]
            elif way=='side':
                for x in range(-5,-2): q[(x,Y+6+i)]=k['h'][1]
            else:
                q[(-5,Y+4+i)]=k['h'][1]; q[(4,Y+4+i)]=k['h'][0]
    if cls=='shade' and way!='down':
        for i in range(5): 
            for x in range(-3 if not side else -5,3 if not side else -3): q[(x,Y+7+i)]=k['h'][1]
    if cls=='shade':
        for i in range(6): q[(-6-(i+step)%2,Y+10+i)]=k['neck']; q[(-5,Y+10+i//2)]=k['neck']
    n=dict(q)
    for (x,y) in q:
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): n.setdefault((x+dx,y+dy),0x120C18)
    for (x,y),c in n.items():
        if 0<=x+13<26 and 0<=y+27<30: p.c[y+27,x+13]=rgb(c); p.a[y+27,x+13]=True
    return p
LET='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
def big(fn,S,t,*a):
    w,h=int(170*S)|1,int(118*S); p=Pic(w,h,S,w//2,int(112*S)-0); fn(p,t,*a); g=p.g*(1-p.c/255*.55); p.c=np.clip(p.c+g*.62,0,255); return p
def pack(pics,colors=52):
    """One palette for a set of pictures, then each as runs: a count and a letter, `/` between rows."""
    keep=np.concatenate([q.c[q.a] for q in pics]).astype(np.uint8); eye=rgb(EYE)
    im=Image.fromarray(keep[None]).quantize(colors-1,method=Image.MEDIANCUT,dither=0) if len(np.unique(keep,axis=0))>colors else None
    pal=np.array(im.getpalette()[:3*(colors-1)]).reshape(-1,3) if im else np.unique(keep,axis=0)
    out=[]
    for q in pics:
        ys,xs=np.nonzero(q.a); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; rows=[]
        for y in range(y0,y1):
            s='';run=0;last=None
            for x in range(x0,x1):
                c='.' if not q.a[y,x] else LET[int(((pal-q.c[y,x])**2).sum(1).argmin())]
                if c==last: run+=1
                else:
                    if last: s+=(str(run) if run>1 else '')+last
                    last,run=c,1
            if last!='.': s+=(str(run) if run>1 else '')+last
            rows.append(s)
        out.append((x1-x0,y1-y0,x0-int(q.ox),y0-int(q.oy),'/'.join(rows)))
    return pal,out

# ---- baking
SWAY=(-1.25,0.0,1.25)
WORLD={1:.36,2:.45,3:.56}
HERO=(.8,1.25)
def edged(p):
    """Adds a dark edge, so small figures stand out from the ground."""
    a=np.pad(p.a,1); near=(a[:-2,1:-1]|a[2:,1:-1]|a[1:-1,:-2]|a[1:-1,2:])&~p.a
    p.c[near]=rgb(0x120C18); p.a|=near
    return p
def flag(c):
    """Marks colours that shine in the dark, and the eyes, which the game colours itself."""
    c=[int(v) for v in c]; n=c[0]<<16|c[1]<<8|c[2]
    if n==EYE: return 0x2000000
    return n|(0x1000000 if max(c)>=215 and max(c)-min(c)>=70 else 0)
def bake():
    inks=[];pics=[];at={}
    def add(name,ps):
        pal,out=pack(ps); at[name]=len(pics); i=len(inks)
        inks.append([flag(c) for c in pal]+[0]*(52-len(pal)))
        pics.extend((i,)+o for o in out)
    for c in('unsworn','shade','beast','noble','v0','v1','v2','v3','peddler'):
        add('PEOPLE' if c=='unsworn' else c,[human(c,w,s) for w in('down','side','up') for s in(0,1,3)])
    for n,f in(('SHADE',shade),('BEAST',beast),('NOBLE',noble)):
        add(n+'_WORLD',[big(f,WORLD[r],t,r,b) for r in(1,2,3) for b in(0,1) for t in SWAY])
        add(n+'_HERO',[big(f,S,t,r,0) for S in HERO for r in(1,2,3) for t in SWAY])
    for n,f,w in(('RIVAL',rival,.36),('HUNTER',hunter,.36),('GHOUL',ghoul,.33),('SIRE',sire,.54),('PRIEST',priest,.38)):
        add(n,[edged(big(f,w,0))]+[big(f,S,t) for S in HERO for t in SWAY[::2]])
    o=['/// Every large figure, drawn by `tools/forms.py`. Do not edit: change that and run it again.','/// `runs` is a count and a letter for each run of pixels, `.` for see-through ones, `/` between rows.','namespace thirst','',
       'pub struct Form { pub ink: u64, pub w: i64, pub h: i64, pub ox: i64, pub oy: i64, pub runs: str }','',
       '/// 0x1000000 marks a colour that shines in the dark, 0x2000000 the eyes.',f'pub const INKS: [[u32; 52]; {len(inks)}] = [']
    for i in inks: o.append('    ['+', '.join('0x%X'%c for c in i)+'],')
    o+=['];','']
    for k,v in at.items():
        if k.isupper(): o.append(f'pub const {k}_AT: u64 = {v}')
    o+=['',f'pub const FORMS: [Form; {len(pics)}] = [']
    for i,w,h,x,y,s in pics: o.append(f'    Form {{ ink: {i}, w: {w}, h: {h}, ox: {x}, oy: {y}, runs: "{s}" }},')
    o+=[']','']
    open('forms.blood','w').write('\n'.join(o)); print(len(pics),'figures',sum(len(p[-1]) for p in pics)//1024,'KB')
if __name__=='__main__': bake()

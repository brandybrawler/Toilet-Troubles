"""Porcelain Club: handcrafted procedural bathroom and expressive stick figure."""
import math,random
from panda3d.core import TextNode,TransparencyAttrib
from geometry import *
from physics import BOWL_Y,ORIGIN,RIM_Z
INK=(.042,.064,.082,1);IVORY=(.96,.94,.87,1);PORCELAIN=(.96,.985,1,1)
NAVY=(.075,.20,.27,1);TEAL=(.12,.47,.48,1);SEA=(.30,.64,.59,1)
ORANGE=(.94,.36,.19,1);GOLD=(1,.75,.15,1);BRASS=(.77,.58,.28,1)
CHROME=(.53,.67,.73,1);WATER=(.10,.58,.68,1);SAND=(.77,.70,.60,1)
def label(p,name,txt,pos,size,col=IVORY):
    t=TextNode(name);t.setText(txt);t.setTextColor(*col);t.setAlign(TextNode.ACenter)
    n=p.attachNewNode(t);n.setPos(*pos);n.setScale(size);n.setLightOff();return n
def shadow(p,x,y,rx,ry):
    for i in range(5):
        s=1-i*.13
        n=sphere(p,'soft contact',(x,y,.028+i*.0008),(rx*s,ry*s,.003),(.025,.06,.07,.10),32,6)
        n.setTransparency(TransparencyAttrib.MAlpha);n.setDepthWrite(False);n.setLightOff()
def bathroom(p):
    rng=random.Random(91)
    box(p,'foundation',(0,0,-.19),(3.1,3.08,.19),NAVY)
    box(p,'grout',(0,0,.001),(3.04,3.02,.008),(.37,.36,.32,1))
    for i in range(12):
        for j in range(12):
            x=-2.75+.5*i;y=-2.75+.5*j
            val=rng.uniform(.86,1.05);col=tuple(min(1,c*val) for c in SAND[:3])+(1,)
            box(p,'limestone tile',(x,y,.012),(.245,.245,.012),col)
            # Sparse inset terrazzo details, no floating geometry.
            for k in range(3):
                a=x+rng.uniform(-.20,.20);b=y+rng.uniform(-.20,.20)
                q=box(p,'stone fleck',(a,b,.025),(.018,.009,.001),rng.choice((IVORY,BRASS,TEAL)))
                q.setH(rng.uniform(0,180))
    box(p,'rear plaster',(0,3.04,1.67),(3.10,.12,1.67),IVORY)
    box(p,'side plaster',(-3.04,0,1.67),(.12,3.05,1.67),(.84,.84,.77,1))
    for i in range(15):
        for j in range(5):
            c=(.07+j*.015,.23+j*.012,.29+j*.015,1)
            gloss(box(p,'rear glazed subway',(-2.8+i*.4,2.905,.17+j*.34),(.194,.018,.164),c))
            gloss(box(p,'side glazed subway',(-2.905,-2.8+i*.4,.17+j*.34),(.018,.194,.164),c))
    for z in (.085,1.76):
        box(p,'rear brass trim',(0,2.87,z),(2.98,.035,.029),BRASS)
        box(p,'side brass trim',(-2.87,0,z),(.035,2.98,.029),BRASS)
    # Arched, illuminated Art Deco wall sign.
    rounded(p,'sign frame',(0,2.85,2.51),(1.03,.055,.42),NAVY)
    rounded(p,'sign inset',(0,2.785,2.51),(.97,.025,.36),BRASS)
    rounded(p,'sign field',(0,2.751,2.51),(.91,.012,.30),INK)
    label(p,'sign title','PORCELAIN CLUB',(0,2.73,2.52),.13)
    label(p,'sign subtitle','THE FINE ART OF AIMING',(0,2.73,2.33),.060,BRASS)
    # Warm opal sconces either side of the central sign.
    for x in (-1.34,1.34):
        box(p,'sconce backplate',(x,2.87,2.52),(.11,.06,.19),BRASS)
        gloss(sphere(p,'opal globe',(x,2.70,2.58),(.12,.12,.19),IVORY)).setLightOff()
        tube(p,'sconce stem',(x,2.74,2.31),(x,2.74,2.45),.04,BRASS)
    # Vanity and integrated stone basin, to the left of the toilet.
    rounded(p,'vanity cabinet',(-2.03,2.39,.48),(.70,.44,.39),NAVY)
    rounded(p,'vanity counter',(-2.03,2.39,.94),(.75,.47,.065),SAND)
    for x in (-2.35,-1.71):
        box(p,'drawer front',(x,1.936,.48),(.29,.02,.30),TEAL)
        tube(p,'drawer pull',(x-.10,1.89,.59),(x+.10,1.89,.59),.022,BRASS)
    gloss(lathe(p,'vessel sink',(-2.03,2.31,.99),[(.22,.20,0),(.34,.27,.06),(.46,.32,.18),(.46,.32,.21),(.40,.27,.21),(.29,.19,.06),(0,0,.035)],PORCELAIN))
    tube(p,'faucet stem',(-2.03,2.68,1),(-2.03,2.68,1.40),.045,BRASS)
    tube(p,'faucet spout',(-2.03,2.68,1.40),(-2.03,2.45,1.40),.04,BRASS)
    # Stylized mirror, intentionally not a real-time reflection.
    mirror=p.attachNewNode('mirror assembly');mirror.setPos(-2.03,2.82,2.17);mirror.setP(90)
    lathe(mirror,'mirror frame',(0,0,0),[(0,0,0),(.65,.66,0),(.65,.66,.055),(0,0,.055)],BRASS,64)
    lathe(mirror,'mirror glass',(0,0,0),[(0,0,.061),(.60,.61,.061)],(.49,.70,.74,1),64).setLightOff()
    for x in (-.13,.09):
        s=box(mirror,'mirror shine',(x,0,.064),(.025,.43,.002),(.80,.92,.91,1));s.setH(-27)
    # Ceramic soap dispenser, terracotta plant and spare towels.
    rounded(p,'soap dispenser',(-2.60,2.47,1.12),(.09,.09,.14),ORANGE)
    tube(p,'soap pump',(-2.60,2.47,1.24),(-2.60,2.47,1.32),.025,BRASS)
    tube(p,'soap nozzle',(-2.60,2.47,1.32),(-2.60,2.36,1.32),.02,BRASS)
    rounded(p,'floating shelf',(2.03,2.70,1.34),(.65,.25,.055),NAVY)
    lathe(p,'plant pot',(2.37,2.63,1.40),[(.14,.14,0),(.21,.21,.29),(.23,.23,.31),(.17,.17,.31)],ORANGE,32)
    for i in range(8):
        angle=i*2.4;dx=.24*math.cos(angle);dy=.19*math.sin(angle);z=1.91+rng.uniform(0,.30)
        tube(p,'plant stem',(2.37,2.63,1.58),(2.37+dx,2.63+dy,z),.012,TEAL,8)
        leaf=sphere(p,'rubber plant leaf',(2.37+dx,2.63+dy,z),(.105,.043,.16),rng.choice((SEA,TEAL)),16,10)
        leaf.setH(math.degrees(angle));leaf.setR(30)
    for i in range(3):
        rounded(p,'folded towel',(1.76,2.66,1.42+i*.10),(.21,.17,.048),IVORY if i%2 else SEA)
    # Paper roll next to toilet, and a brush in its holder.
    tube(p,'paper mount',(-.94,2.87,1.15),(-.94,2.55,1.15),.035,BRASS)
    tube(p,'paper spindle',(-.94,2.55,1.15),(-.59,2.55,1.15),.036,BRASS)
    tube(p,'paper roll',(-.90,2.55,1.15),(-.62,2.55,1.15),.13,IVORY,32)
    box(p,'paper flap',(-.76,2.42,1.00),(.13,.008,.13),PORCELAIN)
    lathe(p,'brush holder',(1.02,1.99,.025),[(.12,.12,0),(.13,.13,.30),(.11,.11,.31)],NAVY,32)
    tube(p,'brush handle',(1.02,1.99,.25),(1.02,1.99,.62),.025,BRASS)
    # Patterned rug with a stitched border, under the player.
    rounded(p,'rug',(0,-1.94,.044),(.88,.69,.023),NAVY)
    for i in range(8):
        box(p,'rug weave',(0,-2.48+i*.155,.070),(.76,.014,.002),SEA)
    for x in (-.78,.78):
        box(p,'rug bound edge',(x,-1.94,.071),(.016,.60,.003),BRASS)
    # Floor drain.
    lathe(p,'drain',(1.85,.05,.026),[(0,0,0),(.17,.17,0),(.17,.17,.01),(0,0,.01)],CHROME,32)
    for i in range(4):box(p,'grate slot',(1.76+.06*i,.05,.039),(.012,.10,.002),INK)
def toilet(p):
    cy=BOWL_Y
    shadow(p,0,cy+.15,.77,.86)
    gloss(lathe(p,'sculpted pedestal',(0,cy+.12,.026),[(0,0,0),(.32,.42,0),(.36,.44,.05),(.34,.40,.12),(.23,.29,.20),(.22,.28,.32),(.31,.39,.45),(.40,.46,.53)],PORCELAIN))
    # Closed ceramic shell turns inward at rim into a concave inner basin.
    gloss(lathe(p,'hollow porcelain bowl',(0,cy,0),[(.28,.36,.40),(.42,.51,.49),(.55,.65,.63),(.61,.72,.80),(.63,.74,.87),(.61,.72,.92),(.55,.65,.945),(.43,.54,.94),(.41,.52,.87),(.35,.45,.73),(.25,.33,.61),(.17,.23,.54),(0,0,.53)],PORCELAIN))
    gloss(lathe(p,'raised ceramic seat ring',(0,cy,0),[(.61,.72,.87),(.64,.75,.90),(.63,.74,.937),(.59,.70,.958),(.47,.58,.958),(.43,.54,.94)],IVORY))
    gloss(lathe(p,'basin water',(0,cy,0),[(.0,.0,.625),(.26,.34,.625)],WATER),80)
    ring(p,'water sheen',(0,cy,.628),.19,.26,.012,(.49,.84,.83,1))
    # Rounded, beveled cistern with separate lid and flush fittings.
    gloss(rounded(p,'cistern',(0,cy+.66,1.25),(.54,.24,.37),PORCELAIN))
    gloss(rounded(p,'cistern lid',(0,cy+.66,1.64),(.57,.27,.045),IVORY))
    gloss(tube(p,'flush button',(0,cy+.66,1.686),(0,cy+.66,1.716),.088,CHROME))
    tube(p,'button split',(0,cy+.59,1.717),(0,cy+.73,1.717),.007,INK)
    for x in (-.32,.32):gloss(rounded(p,'seat hinge',(x,cy+.52,.95),(.075,.08,.035),CHROME))
    label(p,'toilet brand','P C',(0,cy+.411,1.32),.085,TEAL)
    tube(p,'water supply',(.47,cy+.78,.17),(.47,cy+.78,.90),.028,CHROME)
    tube(p,'valve',(.39,cy+.78,.20),(.56,cy+.78,.20),.046,BRASS)
class Stickman:
    def __init__(self,p):
        self.root=p;self.y=-1.95;y=self.y
        shadow(p,0,y,.53,.45)
        self.torso=p.attachNewNode('torso pivot');self.torso.setPos(0,y,1.06)
        # Ink-black lanky limbs, large head and small fitted varsity vest.
        tube(self.torso,'spine',(0,0,0),(0,0,.50),.066,INK)
        sphere(self.torso,'vest',(0,0,.28),(.165,.10,.25),ORANGE)
        tube(self.torso,'back seam',(0,-.101,.12),(0,-.101,.43),.012,IVORY)
        sphere(self.torso,'collar',(0,0,.49),(.105,.085,.055),IVORY)
        sphere(self.torso,'hip',(0,0,0),(.145,.105,.09),NAVY)
        tube(self.torso,'neck',(0,0,.49),(0,0,.65),.047,INK)
        self.head=self.torso.attachNewNode('expressive head');self.head.setPos(0,0,.89)
        sphere(self.head,'head silhouette',(0,0,0),(.252,.245,.274),INK)
        sphere(self.head,'face',(0,.052,.002),(.231,.212,.250),IVORY)
        for x in (-.082,.082):
            sphere(self.head,'eye',(x,.246,.043),(.033,.022,.050),INK,16,10)
            sphere(self.head,'eye glint',(x+.009,.265,.057),(.009,.006,.012),PORCELAIN,12,8)
            brow=tube(self.head,'brow',(x-.035,.237,.118),(x+.035,.237,.103),.013,INK,12)
        tube(self.head,'mouth',(-.04,.25,-.087),(.04,.25,-.087),.012,INK,12)
        for x in (-.236,.236):sphere(self.head,'ear',(x,0,-.008),(.047,.040,.075),IVORY,16,10)
        # Ribbed beanie with small pom, silhouette clear at gameplay distance.
        lathe(self.head,'beanie',(0,0,0),[(.252,.247,.085),(.257,.249,.13),(.238,.23,.23),(.18,.18,.29),(.09,.09,.32),(0,0,.33)],TEAL,48)
        lathe(self.head,'beanie band',(0,0,0),[(.255,.25,.086),(.264,.26,.10),(.264,.26,.15),(.255,.25,.17)],NAVY,48)
        for i in range(20):
            t=i*math.tau/20
            tube(self.head,'beanie stitch',(.263*math.cos(t),.258*math.sin(t),.105),(.263*math.cos(t),.258*math.sin(t),.151),.006,SEA,8)
        sphere(self.head,'pom',(0,0,.34),(.065,.065,.06),ORANGE,16,10)
        self.legs=[]
        for s in (-1,1):
            h=(s*.09,y,1.07);k=(s*.19,y+.015,.57);a=(s*.23,y-.035,.18)
            u=tube(p,'thigh',h,k,.046,INK);l=tube(p,'shin',k,a,.040,INK)
            joint=sphere(p,'knee',k,(.05,.05,.05),INK,16,10)
            self.legs.append((s,u,l,joint))
            rounded(p,'sneaker sole',(s*.23,y+.06,.10),(.105,.205,.042),IVORY)
            rounded(p,'sneaker upper',(s*.23,y+.06,.17),(.103,.19,.058),ORANGE)
            for j in range(3):tube(p,'lace',(s*.23-.047,y+.05+j*.038,.23),(s*.23+.047,y+.05+j*.038,.23),.009,IVORY,8)
        self.arms=[]
        for s in (-1,1):
            shoulder=(s*.14,y,1.48);elbow=(s*.30,y+.09,1.24);hand=(s*.11,y+.26,1.09)
            u=tube(p,'upper arm',shoulder,elbow,.043,INK);l=tube(p,'forearm',elbow,hand,.038,INK)
            e=sphere(p,'elbow',elbow,(.047,.047,.047),INK,16,10)
            glove=p.attachNewNode('glove');sphere(glove,'palm',(0,0,0),(.062,.048,.066),IVORY,16,10)
            sphere(glove,'thumb',(-s*.045,.028,.022),(.025,.028,.040),IVORY,12,8)
            for j in range(3):tube(glove,'glove seam',(-.032+j*.023,.045,-.025),(-.032+j*.023,.046,.016),.004,INK,8)
            self.arms.append((s,u,l,e,glove))
    def pose(self,x,t,active):
        lean=max(-.17,min(.17,x*.13));bob=.008*math.sin(t*7) if active else 0
        self.torso.setX(lean*.5);self.torso.setZ(1.06+bob);self.torso.setR(-lean*38)
        self.head.setH(-18-lean*60);self.head.setR(lean*45);self.head.setP(7 if active else 0)
        for s,u,l,joint in self.legs:
            h=(s*.09+lean*.5,self.y,1.07+bob);k=(s*.19+lean*.15,self.y+.015,.57);a=(s*.23,self.y-.035,.18)
            set_tube(u,h,k,.046);set_tube(l,k,a,.040);joint.setPos(*k)
        for s,u,l,e,g in self.arms:
            a=(s*.14+lean*.65,self.y,1.48+bob);b=(s*.29+lean*.45,self.y+.09,1.22);c=(s*.11+lean*.65,self.y+.27,1.08)
            set_tube(u,a,b,.043);set_tube(l,b,c,.038);e.setPos(*b);g.setPos(*c)

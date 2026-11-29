"""Toilet Trouble — Porcelain Club. Python / Panda3D."""
import math,random,wave,struct
from pathlib import Path
from panda3d.core import (loadPrcFileData,AmbientLight,DirectionalLight,PointLight,Point3,TextNode,TransparencyAttrib,AntialiasAttrib,ClockObject)
loadPrcFileData('', '''window-title Toilet Trouble - Porcelain Club
win-size 1280 800
framebuffer-multisample 1
multisamples 4
sync-video true
background-color .055 .09 .13 1
''')
from direct.showbase.ShowBase import ShowBase
from direct.gui.DirectGui import DirectFrame
from direct.gui.OnscreenText import OnscreenText
from physics import *
from geometry import *
from art import *

def make_sound(path,freq,duration):
    rate=22050
    with wave.open(str(path),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate)
        w.writeframes(b''.join(struct.pack('<h',int(6500*math.sin(math.tau*freq*(i/rate)+.00003*i*i)*(1-i/(rate*duration))**2)) for i in range(int(rate*duration))))

class Game(ShowBase):
    def __init__(self):
        super().__init__();self.disableMouse()
        self.render.setAntialias(AntialiasAttrib.MAuto)
        self.camera.setPos(4.5,-7.7,4.0);self.camera.lookAt(0,.35,1.15)
        self.camLens.setFov(48);self.camLens.setNearFar(.1,60)
        self.room=self.render.attachNewNode('room');bathroom(self.room);toilet(self.room)
        self.actor=self.render.attachNewNode('character');self.stick=Stickman(self.actor)
        self.light_scene()
        self.fx=self.render.attachNewNode('fx');self.fx.setLightOff()
        self.make_fx();self.make_hud()
        self.stage_index=0;self.records={};self.muted=False
        self.load_audio()
        self.accept('mouse1',self.start);self.accept('r',self.reset);self.accept('escape',self.userExit)
        self.accept('m',self.mute);self.accept('enter',self.next_stage)
        for i in range(3):self.accept(str(i+1),self.change_stage,[i])
        self.reset();self.taskMgr.add(self.update,'update')
    def light_scene(self):
        a=AmbientLight('ambient');a.setColor((.52,.53,.59,1));self.render.setLight(self.render.attachNewNode(a))
        for name,h,p,c in [('warm key',-38,-48,(.85,.73,.60,1)),('cool fill',125,-25,(.29,.42,.56,1))]:
            l=DirectionalLight(name);l.setColor(c);n=self.render.attachNewNode(l);n.setHpr(h,p,0);self.render.setLight(n)
        for x in (-1.34,1.34):
            l=PointLight('sconce');l.setColor((.38,.25,.12,1));l.setAttenuation((1,0,.75));n=self.render.attachNewNode(l);n.setPos(x,2.56,2.58);self.room.setLight(n)
    def make_fx(self):
        self.marker=self.fx.attachNewNode('mouse cursor')
        ring(self.marker,'reticle',(0,0,0),.090,.090,.012,IVORY)
        for s in (-1,1):
            box(self.marker,'cursor dash',(s*.12,0,0),(.023,.008,.002),IVORY)
            box(self.marker,'cursor dash',(0,s*.12,0),(.008,.023,.002),IVORY)
        self.marker.setDepthTest(False);self.marker.setDepthWrite(False);self.marker.setBin('fixed',40)
        self.pool=[sphere(self.fx,'droplet',(0,0,-10),(.023,.023,.023),GOLD,10,8) for _ in range(64)]
        self.splash_pool=[sphere(self.fx,'splash',(0,0,-10),(.016,.016,.016),GOLD,8,6) for _ in range(128)]
        self.ripple_pool=[]
        for _ in range(12):
            n=ring(self.fx,'ripple',(0,0,-10),.13,.16,.012,IVORY);n.setTransparency(TransparencyAttrib.MAlpha);self.ripple_pool.append(n)
        self.drops=[];self.splashes=[];self.ripples=[];self.stains=[]
    def ui_text(self,parent,text,pos,scale,color=IVORY,align=TextNode.ALeft):
        return OnscreenText(parent=parent,text=text,pos=pos,scale=scale,fg=color,align=align,mayChange=True,shadow=(.02,.03,.04,.7))
    def panel(self,parent,size):
        DirectFrame(parent=parent,frameColor=(.035,.085,.12,.94),frameSize=size)
    def make_hud(self):
        left=self.a2dTopLeft.attachNewNode('left');left.setPos(.045,0,-.045)
        self.panel(left,(0,.65,-.35,0))
        DirectFrame(parent=left,frameColor=ORANGE,frameSize=(0,.65,-.012,0))
        self.ui_text(left,'TOILET TROUBLE',(.025,-.055),.038)
        self.stage_text=self.ui_text(left,'',(.025,-.098),.025,SEA)
        self.accuracy=self.ui_text(left,'--%',(.025,-.205),.092,GOLD)
        self.ui_text(left,'BOWL ACCURACY',(.028,-.242),.025)
        self.count=self.ui_text(left,'',(.025,-.286),.028)
        self.combo=self.ui_text(left,'',(.025,-.327),.027,SEA)
        right=self.a2dTopRight.attachNewNode('right');right.setPos(-.045,0,-.045)
        self.panel(right,(-.56,0,-.25,0))
        DirectFrame(parent=right,frameColor=SEA,frameSize=(-.56,0,-.012,0))
        self.ui_text(right,'RESERVOIR',(-.53,-.053),.034)
        self.remaining=self.ui_text(right,'100%',(-.03,-.053),.034,GOLD,TextNode.ARight)
        DirectFrame(parent=right,frameColor=(.20,.27,.31,1),frameSize=(-.53,-.03,-.11,-.078))
        self.bar=DirectFrame(parent=right,frameColor=GOLD,frameSize=(0,.50,-.016,.016),pos=(-.53,0,-.094))
        self.points=self.ui_text(right,'',(-.53,-.169),.037)
        self.best=self.ui_text(right,'',(-.53,-.22),.027,SEA)
        bottom=self.a2dBottomCenter.attachNewNode('bottom');bottom.setPos(0,0,.045)
        self.panel(bottom,(-1.10,1.10,0,.145))
        self.status=self.ui_text(bottom,'',(0,.092),.036,GOLD,TextNode.ACenter)
        self.ui_text(bottom,'MOUSE: Aim  |  CLICK: Start  |  R: Retry  |  1-3: Difficulty  |  M: Sound',(0,.033),.028,IVORY,TextNode.ACenter)
        self.result=self.aspect2d.attachNewNode('result')
        self.panel(self.result,(-.66,.66,-.44,.46))
        DirectFrame(parent=self.result,frameColor=ORANGE,frameSize=(-.66,.66,.44,.46))
        self.ui_text(self.result,'ROUND COMPLETE',(0,.35),.055,IVORY,TextNode.ACenter)
        self.grade=self.ui_text(self.result,'',(0,.11),.24,GOLD,TextNode.ACenter)
        self.summary=self.ui_text(self.result,'',(0,-.02),.042,IVORY,TextNode.ACenter)
        self.ui_text(self.result,'ENTER: Next stage  /  R: Retry',(0,-.35),.035,SEA,TextNode.ACenter)
    def load_audio(self):
        self.sounds={}
        try:
            p=Path(__file__).parent/'audio';p.mkdir(exist_ok=True)
            for name,hz,secs in [('hit',800,.075),('rim',390,.10),('floor',180,.12),('complete',550,.35)]:
                f=p/(name+'.wav')
                if not f.exists():make_sound(f,hz,secs)
                self.sounds[name]=self.loader.loadSfx(str(f))
        except OSError:pass
    def sound(self,kind):
        if self.muted or kind not in self.sounds:return
        if kind!='complete' and self.elapsed-self.last_sound<.10:return
        s=self.sounds[kind];s.setVolume(.17 if kind!='complete' else .35);s.play();self.last_sound=self.elapsed
    def mute(self):self.muted=not self.muted
    def reset(self):
        self.score=Score();self.started=False;self.finished=False;self.elapsed=0;self.acc=0;self.emit_acc=0;self.last_sound=-10
        self.aim=(0,BOWL_Y);self.target=self.aim;self.phase=random.uniform(0,math.tau)
        self.rng=random.Random()
        for n in self.pool+self.splash_pool+self.ripple_pool:n.hide()
        for n in self.stains:n.removeNode()
        self.stains.clear();self.drops.clear();self.splashes.clear();self.ripples.clear()
        self.stage_text.setText(STAGES[self.stage_index].name);self.result.hide();self.marker.show();self.refresh()
    def start(self):
        if not self.finished and not self.started:self.started=True;self.elapsed=0
    def change_stage(self,i):self.stage_index=i;self.reset()
    def next_stage(self):
        if self.finished:self.change_stage((self.stage_index+1)%3)
    def mouse_target(self):
        if not self.mouseWatcherNode.hasMouse():return self.target
        a=Point3();b=Point3()
        if not self.camLens.extrude(self.mouseWatcherNode.getMouse(),a,b):return self.target
        a=self.render.getRelativePoint(self.cam,a);b=self.render.getRelativePoint(self.cam,b);d=b-a
        if abs(d.z)<1e-7:return self.target
        t=(RIM_Z-a.z)/d.z
        if t<0:return self.target
        v=a+d*t;return (max(-2.1,min(2.1,v.x)),max(-.7,min(2.35,v.y)))
    def actual_aim(self):
        if not self.started:return self.aim
        return effective_aim(self.aim,self.elapsed,STAGES[self.stage_index],self.score.remaining/self.score.capacity,self.phase)
    def emit(self):
        busy={i for _,i in self.drops};i=next((j for j in range(len(self.pool)) if j not in busy),None)
        if i is None or not self.score.emit():return
        x,y=self.actual_aim();stage=STAGES[self.stage_index]
        x+=self.rng.gauss(0,stage.spread);y+=self.rng.gauss(0,stage.spread*.75)
        d=Drop(*ORIGIN,*aim_velocity(x,y));self.drops.append((d,i));n=self.pool[i];n.setPos(*ORIGIN);n.show()
    def impact_fx(self,kind,x,y,z):
        self.sound(kind)
        busy={p[0] for p in self.splashes}
        for i in [i for i in range(len(self.splash_pool)) if i not in busy][:4 if kind=='hit' else 5]:
            n=self.splash_pool[i];n.setPos(x,y,z+.015);n.setColor(*((.62,.88,.80,1) if kind=='hit' else GOLD));n.show()
            self.splashes.append([i,self.rng.uniform(-.65,.65),self.rng.uniform(-.65,.65),self.rng.uniform(.45,1.2),.33])
        if kind=='hit':
            busy={r[0] for r in self.ripples};i=next((j for j in range(len(self.ripple_pool)) if j not in busy),None)
            if i is not None:
                n=self.ripple_pool[i];n.setPos(x*.45,BOWL_Y+(y-BOWL_Y)*.45,.631);n.show();self.ripples.append([i,.45])
        elif kind=='floor':
            if len(self.stains)>=60:self.stains.pop(0).removeNode()
            n=sphere(self.fx,'puddle',(max(-2.88,min(2.88,x)),max(-2.88,min(2.88,y)),.035),(.105,.075,.004),(.88,.66,.11,.64),16,6)
            n.setTransparency(TransparencyAttrib.MAlpha);self.stains.append(n)
    def step(self,dt):
        stage=STAGES[self.stage_index];self.aim=smooth_aim(self.aim,self.target,dt,stage.lag)
        if self.started and not self.finished:
            self.elapsed+=dt;self.emit_acc+=dt
            while self.emit_acc>=.038 and self.score.remaining:
                self.emit_acc-=.038;self.emit()
        for d,i in self.drops[:]:
            result=d.advance(dt);n=self.pool[i]
            if result:
                self.score.impact(result[0]);self.impact_fx(*result);n.hide();self.drops.remove((d,i))
            else:n.setPos(d.x,d.y,d.z);n.setScale(.020,.028,.020)
        for p in self.splashes[:]:
            i,vx,vy,vz,life=p;n=self.splash_pool[i];p[3]-=5*dt;p[4]-=dt
            n.setPos(n.getX()+vx*dt,n.getY()+vy*dt,n.getZ()+vz*dt)
            if p[4]<=0 or n.getZ()<.025:n.hide();self.splashes.remove(p)
        for r in self.ripples[:]:
            r[1]-=dt;n=self.ripple_pool[r[0]];f=1-max(0,r[1])/.45
            n.setScale(.35+f*.8);n.setColor(.85,.99,.91,max(0,1-f))
            if r[1]<=0:n.hide();self.ripples.remove(r)
        if self.score.complete and not self.finished:
            self.finished=True;self.records[self.stage_index]=max(self.score.points,self.records.get(self.stage_index,0))
            self.sound('complete');self.grade.setText(self.score.grade);s=self.score
            self.summary.setText(f'{s.accuracy:.1f}% accuracy  |  {s.hits}/{s.capacity} in\n{s.rim} rim  /  {s.floor} floor\n{s.points:,} points  /  x{s.best_streak} best streak')
            self.result.show();self.marker.hide()
    def refresh(self):
        s=self.score;self.accuracy.setText(f'{s.accuracy:.0f}%' if s.resolved else '--%')
        self.count.setText(f'IN {s.hits:03d}  RIM {s.rim:03d}  FLOOR {s.floor:03d}')
        self.combo.setText(f'STREAK x{s.streak}   BEST x{s.best_streak}')
        f=s.remaining/s.capacity;self.bar.setScale(max(.001,f),1,1);self.remaining.setText(f'{f*100:.0f}%')
        self.points.setText(f'{s.points:04d} POINTS');self.best.setText(f'PERSONAL BEST {self.records.get(self.stage_index,0):04d}')
        msg='CLICK TO START. KEEP CORRECTING YOUR AIM.'
        if self.finished:msg='ROUND COMPLETE'
        elif self.started:msg='STEADY! STREAM CANNOT BE PAUSED.' if s.remaining else 'LAST DROPS IN FLIGHT...'
        self.status.setText(msg)
    def update(self,task):
        dt=min(.10,ClockObject.getGlobalClock().getDt());self.target=self.mouse_target();self.acc+=dt
        while self.acc>=STEP:self.step(STEP);self.acc-=STEP
        self.marker.setPos(self.target[0],self.target[1],RIM_Z+.045)
        self.stick.pose(self.actual_aim()[0],self.elapsed,self.started and not self.finished)
        self.refresh();return task.cont
if __name__=='__main__':Game().run()
